package com.fiw.fiw_bosses.entity;

import com.fiw.fiw_bosses.config.FluidSettings;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.control.MoveControl;
import net.minecraft.world.phys.Vec3;

/**
 * Boss movement in water and lava, driven by the boss's {@code fluid} settings.
 * <ul>
 *   <li>{@code canSwim}: the boss steers its velocity toward where it wants to go on all three
 *   axes, turns to face that way, and swims straight at its target when the ground path runs out.
 *   {@code swimSpeed} is a multiple of its walking speed.</li>
 *   <li>Otherwise it moves like a vanilla mob in fluids, and {@code swimSpeed} scales that.</li>
 * </ul>
 * On land this is vanilla {@link MoveControl}.
 */
public class SwimMoveControl extends MoveControl {

    // Share of the gap between current and wanted velocity closed each tick: the turn rate.
    private static final double STEER = 0.3;
    // A mob's walking speed in blocks per tick is about speed^2 * 2.15 (a zombie at 0.23 walks ~2.3 blocks/s).
    private static final double WALK_FACTOR = 2.15;
    private static final double MAX_SWIM_SPEED = 1.2;
    // Same speed modifier the melee chase uses on land.
    private static final double CHASE_SPEED = 1.2;
    private static final double WATER_DRAG = 0.8;
    private static final double LAVA_DRAG = 0.5;
    private static final float VANILLA_FLUID_PUSH = 0.02f;

    private final BossEntity boss;
    private boolean chasing;

    public SwimMoveControl(BossEntity boss) {
        super(boss);
        this.boss = boss;
    }

    /** True while the boss swims after a live target; the float goal stays off then. */
    public boolean isChasing() {
        return chasing;
    }

    @Override
    public void tick() {
        chasing = false;
        FluidSettings fluid = boss.fluidSettings();
        boolean inFluid = boss.isInWater() || boss.isInLava();
        if (fluid == null || !inFluid) {
            super.tick();
        } else if (fluid.canSwim) {
            swim(fluid.swimSpeed, boss.isInLava() ? LAVA_DRAG : WATER_DRAG);
        } else {
            super.tick();
            scaleVanillaSwim(fluid.swimSpeed);
        }
    }

    private void swim(float swimSpeed, double drag) {
        LivingEntity target = boss.getTarget();
        Operation op = operation;
        operation = Operation.WAIT;
        mob.setSpeed(0.0f);
        mob.setXxa(0.0f);
        mob.setYya(0.0f);

        Vec3 goal = null;
        double speedScale = 1.0;
        if (target != null && target.isAlive() && (op == Operation.STRAFE || boss.wantsToSwimChase())
                && boss.getSensing().hasLineOfSight(target)) {
            // In sight: swim straight at it. Ground path nodes sit on the bottom and only count as
            // reached at their own height, so a swimmer aiming elsewhere would bob above them.
            chasing = true;
            if (inReach(target)) return;
            goal = new Vec3(target.getX(), target.getY() + (target.getBbHeight() - boss.getBbHeight()) * 0.5, target.getZ());
            speedScale = CHASE_SPEED;
        } else if (op == Operation.MOVE_TO) {
            goal = new Vec3(wantedX, wantedY, wantedZ);
            speedScale = speedModifier;
        }
        if (goal == null) return;

        Vec3 toGoal = goal.subtract(boss.position());
        double distance = toGoal.length();
        if (distance < 0.1) return;

        double walk = boss.getAttributeValue(Attributes.MOVEMENT_SPEED) * speedScale;
        double speed = Math.min(Math.min(walk * walk * WALK_FACTOR * swimSpeed, MAX_SWIM_SPEED), distance);
        // Aim above the wanted velocity so it settles at that speed after the fluid's drag.
        Vec3 wanted = toGoal.scale(speed / distance * (1.0 - drag + STEER * drag) / STEER);
        Vec3 current = boss.getDeltaMovement();
        boss.setDeltaMovement(current.add(wanted.subtract(current).scale(STEER)));

        if (toGoal.horizontalDistanceSqr() > 0.0025) {
            float yaw = (float) (Mth.atan2(toGoal.z, toGoal.x) * Mth.RAD_TO_DEG) - 90.0f;
            boss.setYRot(rotlerp(boss.getYRot(), yaw, 90.0f));
            boss.setYBodyRot(boss.getYRot());
        }
    }

    private boolean inReach(LivingEntity target) {
        double reach = (boss.getBbWidth() + target.getBbWidth()) * 0.5 + 0.5;
        return boss.distanceToSqr(target) <= reach * reach;
    }

    /** Non-swimmers: swimSpeed scales the push a vanilla mob gets in fluids, keeping its direction. */
    private void scaleVanillaSwim(float swimSpeed) {
        if (swimSpeed < 1.0f) {
            Vec3 dm = boss.getDeltaMovement();
            boss.setDeltaMovement(dm.x * swimSpeed, dm.y, dm.z * swimSpeed);
        } else if (swimSpeed > 1.0f) {
            boss.moveRelative(VANILLA_FLUID_PUSH * (swimSpeed - 1.0f), new Vec3(boss.xxa, boss.yya, boss.zza));
        }
    }
}
