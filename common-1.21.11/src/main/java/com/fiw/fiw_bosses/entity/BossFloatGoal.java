package com.fiw.fiw_bosses.entity;

import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.ai.goal.FloatGoal;

/** Vanilla swim-up, except while a swimming boss chases its target (it then picks its own height). */
public class BossFloatGoal extends FloatGoal {

    private final Mob mob;

    public BossFloatGoal(Mob mob) {
        super(mob);
        this.mob = mob;
    }

    @Override
    public boolean canUse() {
        return super.canUse() && !(mob.getMoveControl() instanceof SwimMoveControl swim && swim.isChasing());
    }
}
