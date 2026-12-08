package com.fiw.fiw_bosses.goal;

import com.fiw.fiw_bosses.entity.BossEntity;
import com.fiw.fiw_bosses.util.Colors;
import com.fiw.fiw_bosses.util.TextUtil;
import com.google.gson.JsonObject;
import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.goal.Goal;
import net.minecraft.world.entity.player.Player;

import java.util.EnumSet;
import java.util.List;
import java.util.UUID;

/**
 * Marks one player for doom. When the countdown ends the mark detonates if the boss can
 * still see the player and the player is within range * 1.5; otherwise it fizzles.
 * Holds no goal flags, so the boss keeps moving and fighting during the countdown.
 */
public class DoomMarkGoal extends Goal {

    private static final DustParticleOptions DUST_DOOM =
            new DustParticleOptions(Colors.rgb(0.45f, 0.0f, 0.05f), 1.1f);

    private final BossEntity boss;
    private final double range;
    private final int    delayTicks;
    private final float  damage;
    private final Component warnMessage;
    private final Component escapeMessage;
    private final String taunt;
    private final int    cooldown;

    private int     cooldownTimer;
    private int     tick;
    private int     soundTimer;
    private boolean active;

    private UUID   markedUuid;
    private Player markedPlayer;

    public DoomMarkGoal(BossEntity boss, int cooldownTicks, JsonObject params) {
        this.boss       = boss;
        this.range      = params.has("range")      ? params.get("range").getAsDouble()  : 24.0;
        this.delayTicks = Math.max(1, params.has("delayTicks") ? params.get("delayTicks").getAsInt() : 60);
        this.damage     = params.has("damage")     ? params.get("damage").getAsFloat()  : 20.0f;
        this.taunt      = params.has("taunt")      ? params.get("taunt").getAsString()  : null;
        this.cooldown   = cooldownTicks;

        String warn   = params.has("warnMessage")
                ? params.get("warnMessage").getAsString()
                : "&4You have been marked for doom! Break line of sight!";
        String escape = params.has("escapeMessage")
                ? params.get("escapeMessage").getAsString()
                : "&7The mark fades.";
        this.warnMessage   = warn.isEmpty()   ? null : TextUtil.parseColorCodes(warn);
        this.escapeMessage = escape.isEmpty() ? null : TextUtil.parseColorCodes(escape);

        this.setFlags(EnumSet.noneOf(Flag.class));
    }

    @Override
    public boolean canUse() {
        if (cooldownTimer > 0) { cooldownTimer--; return false; }
        return !findCandidates().isEmpty();
    }

    @Override
    public boolean canContinueToUse() { return active; }

    /** Tick every game tick so delayTicks is real time and the countdown ring stays smooth. */
    @Override
    public boolean requiresUpdateEveryTick() { return true; }

    @Override
    public void start() {
        tick       = 0;
        soundTimer = 0;
        active     = false;
        markedUuid   = null;
        markedPlayer = null;

        if (!(boss.level() instanceof ServerLevel level)) return;

        Player chosen = pickVictim();
        if (chosen == null) return;

        markedPlayer = chosen;
        markedUuid   = chosen.getUUID();
        active       = true;

        sendTaunt(level);
        if (warnMessage != null && chosen instanceof ServerPlayer sp) {
            sp.sendSystemMessage(warnMessage);
        }

        level.playSound(null, chosen.getX(), chosen.getY(), chosen.getZ(),
                SoundEvents.ELDER_GUARDIAN_CURSE, SoundSource.HOSTILE, 0.8f, 0.7f);
        level.sendParticles(ParticleTypes.SCULK_SOUL,
                chosen.getX(), headY(chosen), chosen.getZ(), 12, 0.3, 0.2, 0.3, 0.03);
    }

    @Override
    public void tick() {
        if (!active) return;
        if (!(boss.level() instanceof ServerLevel level)) return;

        if (!boss.isAlive() || !markStillValid(level)) {
            cancel();
            return;
        }

        tick++;
        Player player = markedPlayer;
        double progress = Math.min(1.0, (double) tick / delayTicks);

        spawnRing(level, player, progress);
        tickSound(level, player, progress);

        if (tick >= delayTicks) {
            resolve(level, player);
        }
    }

    @Override
    public void stop() {
        cooldownTimer = cooldown;
        cancel();
    }

    // ── Countdown ────────────────────────────────────────────────────────────

    /** False when the player died, logged out, changed dimension or respawned. */
    private boolean markStillValid(ServerLevel level) {
        if (markedUuid == null || markedPlayer == null) return false;
        Player current = level.getPlayerByUUID(markedUuid);
        return current == markedPlayer
                && current.isAlive()
                && !current.isSpectator()
                && !current.isCreative();
    }

    private void spawnRing(ServerLevel level, Player player, double progress) {
        double y      = headY(player);
        double radius = 0.9 - 0.45 * progress;
        int    points = 10;
        double spin   = tick * (0.15 + 0.25 * progress);
        for (int i = 0; i < points; i++) {
            double a = spin + Math.PI * 2.0 * i / points;
            level.sendParticles(DUST_DOOM,
                    player.getX() + Math.cos(a) * radius, y, player.getZ() + Math.sin(a) * radius,
                    1, 0, 0, 0, 0);
        }
        if (tick % 3 == 0) {
            double a = level.getRandom().nextDouble() * Math.PI * 2.0;
            level.sendParticles(ParticleTypes.SMOKE,
                    player.getX() + Math.cos(a) * radius, y, player.getZ() + Math.sin(a) * radius,
                    1, 0, 0, 0, 0.01);
        }
    }

    /** Clicks faster and higher as the countdown runs out. */
    private void tickSound(ServerLevel level, Player player, double progress) {
        if (soundTimer > 0) { soundTimer--; return; }
        int remaining = delayTicks - tick;
        soundTimer = Math.max(2, Math.min(20, remaining / 4));
        level.playSound(null, player.getX(), player.getY(), player.getZ(),
                SoundEvents.WARDEN_TENDRIL_CLICKS, SoundSource.HOSTILE,
                1.0f, 0.6f + 1.2f * (float) progress);
    }

    // ── Resolution ───────────────────────────────────────────────────────────

    private void resolve(ServerLevel level, Player player) {
        double leash = range * 1.5;
        boolean inRange = player.distanceToSqr(boss) <= leash * leash;
        boolean seen    = boss.getSensing().hasLineOfSight(player);

        if (inRange && seen) {
            detonate(level, player);
        } else {
            fizzle(level, player);
        }
        active = false;
    }

    private void detonate(ServerLevel level, Player player) {
        boss.dealAbilityDamage(player, boss.damageSources().magic(), damage);

        double x = player.getX();
        double y = player.getY() + player.getBbHeight() * 0.5;
        double z = player.getZ();
        level.sendParticles(DUST_DOOM, x, y, z, 40, 0.5, 0.8, 0.5, 0.0);
        level.sendParticles(ParticleTypes.SCULK_SOUL, x, y, z, 20, 0.4, 0.6, 0.4, 0.08);
        level.sendParticles(ParticleTypes.LARGE_SMOKE, x, y, z, 12, 0.4, 0.5, 0.4, 0.04);
        level.playSound(null, x, y, z,
                SoundEvents.LIGHTNING_BOLT_IMPACT, SoundSource.HOSTILE, 2.0f, 0.5f);
    }

    private void fizzle(ServerLevel level, Player player) {
        double x = player.getX();
        double y = headY(player);
        double z = player.getZ();
        level.sendParticles(ParticleTypes.POOF, x, y, z, 20, 0.35, 0.15, 0.35, 0.02);
        level.sendParticles(ParticleTypes.SOUL, x, y, z, 6, 0.25, 0.1, 0.25, 0.03);
        level.playSound(null, x, y, z,
                SoundEvents.GENERIC_EXTINGUISH_FIRE, SoundSource.HOSTILE, 1.0f, 0.6f);

        if (escapeMessage != null && player instanceof ServerPlayer sp) {
            sp.sendSystemMessage(escapeMessage);
        }
    }

    /** Drops the mark without damage or messages. */
    private void cancel() {
        active       = false;
        markedUuid   = null;
        markedPlayer = null;
    }

    // ── Helpers ──────────────────────────────────────────────────────────────

    private Player pickVictim() {
        LivingEntity target = boss.getTarget();
        if (target instanceof Player p && isValidVictim(p)) return p;

        List<Player> candidates = findCandidates();
        if (candidates.isEmpty()) return null;
        return candidates.get(boss.getRandom().nextInt(candidates.size()));
    }

    private List<Player> findCandidates() {
        if (!(boss.level() instanceof ServerLevel level)) return List.of();
        return level.getEntitiesOfClass(Player.class, boss.getBoundingBox().inflate(range),
                this::isValidVictim);
    }

    private boolean isValidVictim(Player p) {
        return p.isAlive() && !p.isSpectator() && !p.isCreative()
                && p.level() == boss.level()
                && boss.canAbilityHit(p)
                && p.distanceToSqr(boss) <= range * range;
    }

    private static double headY(Player player) {
        return player.getY() + player.getBbHeight() + 0.5;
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
