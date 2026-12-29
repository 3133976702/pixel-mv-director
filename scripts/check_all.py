"""Run the four metadata checks on one manifest."""
import continuity_check
import motion_check
import sync_check
import timeline_check
from _qc import run


if __name__ == "__main__":
    raise SystemExit(run(timeline_check.check, continuity_check.check,
                         motion_check.check, sync_check.check))
