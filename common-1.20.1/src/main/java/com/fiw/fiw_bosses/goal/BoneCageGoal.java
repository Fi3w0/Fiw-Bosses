package com.fiw.fiw_bosses.goal;

import com.fiw.fiw_bosses.util.Colors;

import com.fiw.fiw_bosses.entity.BossEntity;
import com.fiw.fiw_bosses.util.TextUtil;
import com.google.gson.JsonObject;
import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.goal.Goal;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.EnumSet;
import java.util.Iterator;
import java.util.List;

/**
 * Traps players in short-lived bone cages: a particle cylinder around each victim's
 * position at cast. No blocks are placed. Caged players are slowed, and anyone who
 * crosses the wall (walking, sprinting, knockback, ender pearl) is put back inside and
 * takes wall damage. The goal holds no flags, so the boss keeps moving and fighting.
 */
public class BoneCageGoal extends Goal {

    private static final double CAGE_HEIGHT = 3.0;
    private static final int WALL_HIT_INTERVAL = 10;
    private static final int SLOW_REFRESH = 5;
    private static final int DRAW_INTERVAL = 3;

    private static final DustParticleOptions DUST_BONE =
            new DustParticleOptions(Colors.rgb(0.93f, 0.91f, 0.82f), 1.0f);
    private static final DustParticleOptions DUST_BONE_SMALL =
            new DustParticleOptions(Colors.rgb(1.0f, 1.0f, 0.95f), 0.7f);
    private static final BlockParticleOption BONE_CRUMBS =
            new BlockParticleOption(ParticleTypes.BLOCK, Blocks.BONE_BLOCK.defaultBlockState());

    private static class Cage {
        final Player player;
        final Vec3 center;
        int lastWallHit = -WALL_HIT_INTERVAL;

        Cage(Player player, Vec3 center) {
            this.player = player;
            this.center = center;
        }
    }

    private final BossEntity boss;
    private final double range;
    private final double radius;
    private final int durationTicks;
    private final float wallDamage;
    private final int slowness;
    private final int maxTargets;
    private final String taunt;
    private final int cooldown;

    private int cooldownTimer;
    private int tick;
    private boolean active;
    private final List<Cage> cages = new ArrayList<>();

    public BoneCageGoal(BossEntity boss, int cooldownTicks, JsonObject params) {
        this.boss          = boss;
        this.range         = params.has("range")         ? params.get("range").getAsDouble()        : 16.0;
        this.radius        = Math.max(1.0, params.has("radius") ? params.get("radius").getAsDouble() : 2.5);
        this.durationTicks = Math.max(1, params.has("durationTicks") ? params.get("durationTicks").getAsInt() : 80);
        this.wallDamage    = params.has("wallDamage")    ? params.get("wallDamage").getAsFloat()    : 4.0f;
        this.slowness      = params.has("slowness")      ? params.get("slowness").getAsInt()        : 1;
        this.maxTargets    = Math.max(1, params.has("maxTargets") ? params.get("maxTargets").getAsInt() : 1);
        this.taunt         = params.has("taunt")         ? params.get("taunt").getAsString()        : null;
        this.cooldown      = cooldownTicks;
        // No flags: the cage lasts on its own while movement, look and other abilities keep running.
        this.setFlags(EnumSet.noneOf(Flag.class));
    }

    @Override
    public boolean canUse() {
        if (cooldownTimer > 0) { cooldownTimer--; return false; }
        return boss.isAlive() && !findTargets().isEmpty();
    }

    @Override
    public boolean canContinueToUse() {
        return active;
    }

    // Wall checks must run every game tick, otherwise a sprinting player slips out between AI ticks.
    @Override
    public boolean requiresUpdateEveryTick() {
        return true;
    }

    @Override
    public void start() {
        tick = 0;
        active = true;
        cages.clear();
        if (boss.level().isClientSide()) return;
        ServerLevel level = (ServerLevel) boss.level();

        for (Player player : findTargets()) {
            Cage cage = new Cage(player, player.position());
            cages.add(cage);
            applySlowness(player);
            level.playSound(null, cage.center.x, cage.center.y, cage.center.z,
                    SoundEvents.SKELETON_AMBIENT, SoundSource.HOSTILE, 1.4f, 0.6f);
            level.playSound(null, cage.center.x, cage.center.y, cage.center.z,
                    SoundEvents.BONE_BLOCK_PLACE, SoundSource.HOSTILE, 1.2f, 0.7f);
            level.sendParticles(BONE_CRUMBS, cage.center.x, cage.center.y + 0.2, cage.center.z,
                    30, radius * 0.5, 0.2, radius * 0.5, 0.1);
            drawCage(level, cage);
        }

        if (cages.isEmpty()) {
            active = false;
            return;
        }
        sendTaunt(level);
    }

    @Override
    public void tick() {
        if (!active) return;
        tick++;
        if (boss.level().isClientSide()) return;
        ServerLevel level = (ServerLevel) boss.level();

        if (!boss.isAlive()) {
            active = false;
            return;
        }

        Iterator<Cage> iterator = cages.iterator();
        while (iterator.hasNext()) {
            Cage cage = iterator.next();
            if (shouldRelease(cage.player)) {
                breakCage(level, cage);
                iterator.remove();
                continue;
            }

            Player player = cage.player;
            if (tick % SLOW_REFRESH == 0) applySlowness(player);
            containPlayer(level, cage);
            if (tick % DRAW_INTERVAL == 0) drawCage(level, cage);
        }

        if (tick >= durationTicks || cages.isEmpty()) {
            active = false;
        }
    }

    @Override
    public void stop() {
        active = false;
        cooldownTimer = cooldown;
        if (!boss.level().isClientSide() && !cages.isEmpty()) {
            ServerLevel level = (ServerLevel) boss.level();
            for (Cage cage : cages) {
                breakCage(level, cage);
            }
        }
        cages.clear();
    }

    private List<Player> findTargets() {
        if (boss.level().isClientSide()) return List.of();
        ServerLevel level = (ServerLevel) boss.level();
        double rangeSq = range * range;
        List<Player> players = level.getEntitiesOfClass(Player.class, boss.getBoundingBox().inflate(range),
                p -> isValidVictim(p) && p.distanceToSqr(boss) <= rangeSq);
        players.sort(Comparator.comparingDouble(p -> p.distanceToSqr(boss)));

        // Current target first, then nearest.
        LivingEntity target = boss.getTarget();
        if (target instanceof Player targetPlayer && players.remove(targetPlayer)) {
            players.add(0, targetPlayer);
        }
        if (players.size() > maxTargets) {
            return new ArrayList<>(players.subList(0, maxTargets));
        }
        return players;
    }

    private boolean isValidVictim(Player player) {
        return player.isAlive() && !player.isSpectator() && !player.isCreative()
                && boss.canAbilityHit(player);
    }

    /** Death, logout, dimension change or a switch to creative/spectator frees the player. */
    private boolean shouldRelease(Player player) {
        return !player.isAlive() || player.isRemoved() || player.level() != boss.level()
                || player.isSpectator() || player.isCreative();
    }

    private void applySlowness(Player player) {
        if (slowness < 0) return;
        // Short refreshes so the slow fades right after the cage ends.
        int remaining = Math.max(1, durationTicks - tick);
        player.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN,
                Math.min(SLOW_REFRESH * 2, remaining), slowness, false, true));
    }

    /** Puts a player who crossed the wall back inside and strips their outward velocity. */
    private void containPlayer(ServerLevel level, Cage cage) {
        Player player = cage.player;
        double dx = player.getX() - cage.center.x;
        double dz = player.getZ() - cage.center.z;
        double distSq = dx * dx + dz * dz;
        if (distSq <= radius * radius) return;

        double dist = Math.sqrt(distSq);
        double nx = dx / dist;
        double nz = dz / dist;
        double inner = Math.max(0.0, radius - 0.3);
        // A mount would carry the player straight back out, so dismount first.
        if (player.isPassenger()) player.stopRiding();
        player.teleportTo(cage.center.x + nx * inner, player.getY(), cage.center.z + nz * inner);

        Vec3 velocity = player.getDeltaMovement();
        double outward = velocity.x * nx + velocity.z * nz;
        if (outward > 0) {
            velocity = new Vec3(velocity.x - outward * nx, velocity.y, velocity.z - outward * nz);
        }
        player.setDeltaMovement(velocity);
        player.hurtMarked = true;

        if (tick - cage.lastWallHit >= WALL_HIT_INTERVAL) {
            cage.lastWallHit = tick;
            if (wallDamage > 0) {
                boss.dealAbilityDamage(player, boss.damageSources().magic(), wallDamage);
            }
            level.playSound(null, player.getX(), player.getY(), player.getZ(),
                    SoundEvents.SKELETON_HURT, SoundSource.HOSTILE, 0.8f, 0.7f);
            level.sendParticles(BONE_CRUMBS, player.getX(), player.getY() + 1.0, player.getZ(),
                    10, 0.25, 0.4, 0.25, 0.05);
        }
    }

    private void drawCage(ServerLevel level, Cage cage) {
        Vec3 c = cage.center;
        int pillars = Math.max(6, (int) Math.round(radius * 3.0));
        for (int i = 0; i < pillars; i++) {
            double a = Math.PI * 2.0 * i / pillars;
            double px = c.x + Math.cos(a) * radius;
            double pz = c.z + Math.sin(a) * radius;
            for (double y = 0.0; y <= CAGE_HEIGHT + 0.01; y += 0.6) {
                level.sendParticles(DUST_BONE, px, c.y + y, pz, 1, 0.0, 0.0, 0.0, 0.0);
            }
        }

        int ringPoints = Math.max(12, (int) Math.round(Math.PI * 2.0 * radius * 2.0));
        for (int i = 0; i < ringPoints; i++) {
            double a = Math.PI * 2.0 * i / ringPoints;
            double px = c.x + Math.cos(a) * radius;
            double pz = c.z + Math.sin(a) * radius;
            level.sendParticles(DUST_BONE_SMALL, px, c.y + 0.05, pz, 1, 0.0, 0.0, 0.0, 0.0);
            level.sendParticles(DUST_BONE_SMALL, px, c.y + CAGE_HEIGHT, pz, 1, 0.0, 0.0, 0.0, 0.0);
        }

        if (tick % 12 == 0) {
            double a = boss.getRandom().nextDouble() * Math.PI * 2.0;
            level.sendParticles(BONE_CRUMBS, c.x + Math.cos(a) * radius,
                    c.y + boss.getRandom().nextDouble() * CAGE_HEIGHT, c.z + Math.sin(a) * radius,
                    3, 0.05, 0.1, 0.05, 0.0);
        }
    }

    private void breakCage(ServerLevel level, Cage cage) {
        Vec3 c = cage.center;
        level.playSound(null, c.x, c.y, c.z,
                SoundEvents.BONE_BLOCK_BREAK, SoundSource.HOSTILE, 1.3f, 0.7f);
        int pillars = Math.max(6, (int) Math.round(radius * 3.0));
        for (int i = 0; i < pillars; i++) {
            double a = Math.PI * 2.0 * i / pillars;
            double px = c.x + Math.cos(a) * radius;
            double pz = c.z + Math.sin(a) * radius;
            level.sendParticles(BONE_CRUMBS, px, c.y + CAGE_HEIGHT * 0.5, pz,
                    8, 0.1, CAGE_HEIGHT * 0.3, 0.1, 0.1);
        }
        level.sendParticles(ParticleTypes.POOF, c.x, c.y + 1.0, c.z,
                12, radius * 0.5, 0.6, radius * 0.5, 0.02);
    }

    private void sendTaunt(ServerLevel level) {
        if (taunt == null) return;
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
}
