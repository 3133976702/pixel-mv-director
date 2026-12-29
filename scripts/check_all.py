"""Run the metadata checks and any requested video probes."""
import camera_check
import continuity_check
import motion_check
import sync_check
import timeline_check
from _qc import run


if __name__ == "__main__":
    raise SystemExit(run(timeline_check.check, continuity_check.check,
                         motion_check.check, sync_check.check, camera_check.check_camera,
                         allow_observations=True, allow_video=True))
