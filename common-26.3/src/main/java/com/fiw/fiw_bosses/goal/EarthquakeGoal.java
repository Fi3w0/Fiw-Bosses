package com.fiw.fiw_bosses.goal;

import com.fiw.fiw_bosses.entity.BossEntity;
import com.fiw.fiw_bosses.util.Colors;
import com.fiw.fiw_bosses.util.TextUtil;
import com.google.gson.JsonObject;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.goal.Goal;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.EnumSet;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.UUID;

/**
 * A fissure that runs along the ground from the boss toward its target and
 * launches every player it passes under. Purely visual: no block is changed.
 */
public class EarthquakeGoal extends Goal {

    private final BossEntity boss;
    private final double range;
    private final double length;
    private final double halfWidth;
    private final double speed;
    private final int windupTicks;
    private final float damage;
    private final double launchPower;
    private final String taunt;
    private final int cooldown;

    private int cooldownTimer;
    private int tick;
    private boolean active;

    // Fissure state, set when the windup ends.
    private boolean traveling;
    private double originX, originZ;
    private double dirX, dirZ;
    private double traveled;
    private double headX, headZ;
    private int headFeetY;
    private int steps;

    private final Set<UUID> hitPlayers = new HashSet<>();

    /** Returned by {@link #findFeet} when the fissure cannot continue. */
    private static final int NO_GROUND = Integer.MIN_VALUE;
    /** How far down the fissure follows a drop before it stops. */
    private static final int MAX_DROP = 4;
    /** How far below the boss the start of the fissure may be. */
    private static final int MAX_START_DROP = 8;
    /** Ground checks happen at most this far apart, so fast fissures still see every wall. */
    private static final double SUB_STEP = 0.5;
    private static final int SOUND_EVERY_STEPS = 3;

    public EarthquakeGoal(BossEntity boss, int cooldownTicks, JsonObject params) {
        this.boss        = boss;
        this.range       = params.has("range")       ? params.get("range").getAsDouble()       : 20.0;
        this.length      = params.has("length")      ? params.get("length").getAsDouble()      : 16.0;
        this.halfWidth   = (params.has("width")      ? params.get("width").getAsDouble()       : 3.0) / 2.0;
        this.speed       = Math.max(0.05, params.has("speed") ? params.get("speed").getAsDouble() : 0.4);
        this.windupTicks = Math.max(1, params.has("windupTicks") ? params.get("windupTicks").getAsInt() : 40);
        this.damage      = params.has("damage")      ? params.get("damage").getAsFloat()       : 8.0f;
        this.launchPower = params.has("launchPower") ? params.get("launchPower").getAsDouble() : 0.9;
        this.taunt       = params.has("taunt")       ? params.get("taunt").getAsString()       : null;
        this.cooldown    = cooldownTicks;
        this.setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK));
    }

    // Ticks every game tick so speed and windupTicks are real ticks.
    @Override
    public boolean requiresUpdateEveryTick() { return true; }

    @Override
    public boolean canUse() {
        if (cooldownTimer > 0) { cooldownTimer--; return false; }
        LivingEntity target = boss.getTarget();
        return target != null && target.isAlive()
                && boss.distanceTo(target) <= range;
    }

    @Override
    public boolean canContinueToUse() {
        return active;
    }

    @Override
    public void start() {
        tick = 0;
        active = true;
        traveling = false;
        steps = 0;
        hitPlayers.clear();
        boss.getNavigation().stop();

        if (!(boss.level() instanceof ServerLevel level)) return;

        if (taunt != null) {
            var bossName = boss.getCustomName();
            Component tauntText = Component.literal("[").withStyle(ChatFormatting.DARK_GRAY)
                    .append(bossName != null ? bossName.copy() : Component.literal("Boss"))
                    .append(Component.literal("] ").withStyle(ChatFormatting.DARK_GRAY))
                    .append(TextUtil.parseColorCodes(taunt));
            for (var player : level.players()) {
                if (player.distanceToSqr(boss) <= 48 * 48) {
                    player.sendSystemMessage(tauntText);
                }
            }
        }

        level.playSound(null, boss.getX(), boss.getY(), boss.getZ(),
                SoundEvents.IRON_GOLEM_DAMAGE, SoundSource.HOSTILE, 1.5f, 0.3f);
    }

    @Override
    public void tick() {
        tick++;
        if (!(boss.level() instanceof ServerLevel level)) { active = false; return; }

        if (!traveling) {
            boss.getNavigation().stop();
            LivingEntity target = boss.getTarget();
            if (target != null) boss.getLookControl().setLookAt(target, 30, 30);

            windupEffects(level);
            if (tick >= windupTicks) beginFissure(level, target);
            return;
        }

        advance(level);
    }

    @Override
    public void stop() {
        cooldownTimer = cooldown;
        active = false;
        traveling = false;
    }

    // ── Windup ───────────────────────────────────────────────────────────────

    private void windupEffects(ServerLevel level) {
        float progress = (float) tick / windupTicks;
        BlockPos below = BlockPos.containing(boss.getX(), boss.getY() - 0.2, boss.getZ());
        BlockState ground = level.getBlockState(below);
        BlockParticleOption crack = ground.isAir() ? null
                : new BlockParticleOption(ParticleTypes.BLOCK, ground);
        DustParticleOptions dust = new DustParticleOptions(Colors.rgb(0.45f, 0.32f, 0.2f), 1.4f);

        double radius = 0.6 + boss.getBbWidth() * 0.5 + progress * 1.2;
        int points = 6 + (int) (progress * 8);
        for (int i = 0; i < points; i++) {
            double angle = level.getRandom().nextDouble() * Math.PI * 2;
            double r = radius * (0.5 + level.getRandom().nextDouble() * 0.5);
            double px = boss.getX() + Math.cos(angle) * r;
            double pz = boss.getZ() + Math.sin(angle) * r;
            if (crack != null) {
                level.sendParticles(crack, px, boss.getY() + 0.1, pz, 1, 0.05, 0.05, 0.05, 0.1);
            }
            level.sendParticles(dust, px, boss.getY() + 0.05, pz, 1, 0.05, 0.0, 0.05, 0.0);
        }
        if (tick % 4 == 0) {
            level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE,
                    boss.getX(), boss.getY() + 0.1, boss.getZ(),
                    2, radius * 0.4, 0.05, radius * 0.4, 0.01);
        }
        if (tick % 5 == 0) {
            level.playSound(null, boss.getX(), boss.getY(), boss.getZ(),
                    SoundEvents.STONE_BREAK, SoundSource.HOSTILE, 1.0f + progress, 0.5f);
        }
    }

    /** Locks the direction toward the target and starts the fissure at the boss's feet. */
    private void beginFissure(ServerLevel level, LivingEntity target) {
        double dx;
        double dz;
        if (target != null && target.isAlive()) {
            dx = target.getX() - boss.getX();
            dz = target.getZ() - boss.getZ();
        } else {
            Vec3 look = boss.getLookAngle();
            dx = look.x;
            dz = look.z;
        }
        double len = Math.sqrt(dx * dx + dz * dz);
        if (len < 1.0e-4) {
            Vec3 look = boss.getLookAngle();
            dx = look.x;
            dz = look.z;
            len = Math.sqrt(dx * dx + dz * dz);
        }
        if (len < 1.0e-4) { active = false; return; }

        dirX = dx / len;
        dirZ = dz / len;
        originX = boss.getX();
        originZ = boss.getZ();
        headX = originX;
        headZ = originZ;
        traveled = 0;

        int startY = BlockPos.containing(boss.getX(), boss.getY() + 0.01, boss.getZ()).getY();
        headFeetY = findFeet(level, headX, headZ, startY, MAX_START_DROP);
        if (headFeetY == NO_GROUND) { active = false; return; }

        traveling = true;
        level.playSound(null, boss.getX(), boss.getY(), boss.getZ(),
                SoundEvents.GENERIC_EXPLODE, SoundSource.HOSTILE, 1.5f, 0.5f);
    }

    // ── Fissure travel ───────────────────────────────────────────────────────

    private void advance(ServerLevel level) {
        double prevX = headX;
        double prevZ = headZ;
        int minFeet = headFeetY;
        int maxFeet = headFeetY;
        boolean blocked = false;

        double goal = Math.min(length, traveled + speed);
        while (traveled < goal) {
            double next = Math.min(goal, traveled + SUB_STEP);
            double nx = originX + dirX * next;
            double nz = originZ + dirZ * next;
            int feet = findFeet(level, nx, nz, headFeetY, MAX_DROP);
            if (feet == NO_GROUND) { blocked = true; break; }
            traveled = next;
            headX = nx;
            headZ = nz;
            headFeetY = feet;
            minFeet = Math.min(minFeet, feet);
            maxFeet = Math.max(maxFeet, feet);
        }

        steps++;
        erupt(level);
        launchPlayers(level, prevX, prevZ, minFeet, maxFeet);

        if (blocked || traveled >= length) {
            level.sendParticles(ParticleTypes.LARGE_SMOKE,
                    headX, headFeetY + 0.2, headZ, 6, 0.4, 0.3, 0.4, 0.02);
            level.playSound(null, headX, headFeetY, headZ,
                    SoundEvents.STONE_BREAK, SoundSource.HOSTILE, 1.5f, 0.4f);
            active = false;
        }
    }

    private void erupt(ServerLevel level) {
        BlockState ground = level.getBlockState(BlockPos.containing(headX, headFeetY - 1, headZ));
        double y = headFeetY + 0.1;

        if (!ground.isAir()) {
            BlockParticleOption debris = new BlockParticleOption(ParticleTypes.BLOCK, ground);
            level.sendParticles(debris, headX, y, headZ, 14, 0.3, 0.3, 0.3, 0.2);
            // A row across the fissure so its width reads on the ground.
            double perpX = -dirZ;
            double perpZ = dirX;
            for (int i = -2; i <= 2; i++) {
                double off = halfWidth * i / 2.0;
                level.sendParticles(debris, headX + perpX * off, y, headZ + perpZ * off,
                        2, 0.1, 0.1, 0.1, 0.1);
            }
        }
        level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE,
                headX, y, headZ, 1, 0.2, 0.05, 0.2, 0.02);
        level.sendParticles(ParticleTypes.CRIT,
                headX, y, headZ, 3, halfWidth * 0.4, 0.1, halfWidth * 0.4, 0.15);

        if (steps % SOUND_EVERY_STEPS == 1) {
            level.playSound(null, headX, y, headZ,
                    SoundEvents.STONE_BREAK, SoundSource.HOSTILE, 1.3f, 0.6f);
        }
    }

    /** Hits every player within halfWidth (horizontal) of the segment the head moved along this tick. */
    private void launchPlayers(ServerLevel level, double fromX, double fromZ, int minFeet, int maxFeet) {
        AABB box = new AABB(
                Math.min(fromX, headX) - halfWidth, minFeet - 0.5, Math.min(fromZ, headZ) - halfWidth,
                Math.max(fromX, headX) + halfWidth, maxFeet + 2.0, Math.max(fromZ, headZ) + halfWidth);

        List<Player> players = level.getEntitiesOfClass(Player.class, box,
                p -> boss.canAbilityHit(p) && !p.isSpectator() && !p.isCreative()
                        && !hitPlayers.contains(p.getUUID()));

        for (Player player : players) {
            if (horizontalDistToSegment(player.getX(), player.getZ(), fromX, fromZ, headX, headZ) > halfWidth) {
                continue;
            }
            hitPlayers.add(player.getUUID());
            if (damage > 0) boss.dealAbilityDamage(player, boss.damageSources().mobAttack(boss), damage);

            // Set after the damage so the hit's own knockback cannot cancel the launch.
            Vec3 vel = player.getDeltaMovement();
            player.setDeltaMovement(vel.x, launchPower, vel.z);
            player.syncVelocity = true;

            BlockState ground = level.getBlockState(player.blockPosition().below());
            if (!ground.isAir()) {
                level.sendParticles(new BlockParticleOption(ParticleTypes.BLOCK, ground),
                        player.getX(), player.getY() + 0.1, player.getZ(), 20, 0.4, 0.2, 0.4, 0.3);
            }
            level.sendParticles(ParticleTypes.CRIT,
                    player.getX(), player.getY() + 0.5, player.getZ(), 8, 0.4, 0.3, 0.4, 0.2);
            level.playSound(null, player.getX(), player.getY(), player.getZ(),
                    SoundEvents.IRON_GOLEM_DAMAGE, SoundSource.HOSTILE, 1.0f, 0.6f);
        }
    }

    // ── Ground following ─────────────────────────────────────────────────────

    /**
     * Feet level (first free block above the ground) of the column at x/z, starting from
     * {@code feetY}. Steps up one block like a walking mob; a taller wall, a drop deeper than
     * {@code maxDrop} or an unloaded chunk returns {@link #NO_GROUND}.
     */
    private static int findFeet(ServerLevel level, double x, double z, int feetY, int maxDrop) {
        BlockPos feet = BlockPos.containing(x, feetY, z);
        if (!level.isLoaded(feet)) return NO_GROUND;

        if (blocks(level, feet)) {
            return blocks(level, feet.above()) ? NO_GROUND : feetY + 1;
        }
        BlockPos pos = feet;
        for (int d = 0; d <= maxDrop; d++) {
            BlockPos below = pos.below();
            if (blocks(level, below)) return feetY - d;
            pos = below;
        }
        return NO_GROUND;
    }

    private static boolean blocks(ServerLevel level, BlockPos pos) {
        return !level.getBlockState(pos).getCollisionShape(level, pos).isEmpty();
    }

    private static double horizontalDistToSegment(double px, double pz,
                                                  double ax, double az, double bx, double bz) {
        double sx = bx - ax;
        double sz = bz - az;
        double lenSq = sx * sx + sz * sz;
        double t = lenSq < 1.0e-8 ? 0 : ((px - ax) * sx + (pz - az) * sz) / lenSq;
        t = Math.max(0, Math.min(1, t));
        double cx = ax + sx * t - px;
        double cz = az + sz * t - pz;
        return Math.sqrt(cx * cx + cz * cz);
    }
}
