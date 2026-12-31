import sys
import threading
import time

JOINT_LIMITS = {"shoulder": (-90, 90), "elbow": (0, 135), "wrist": (-180, 180)}


class JointLimitError(ValueError):
    pass


def validate_pose(pose):
    for joint, angle in pose.items():
        low, high = JOINT_LIMITS[joint]
        if not low <= angle <= high:
            raise JointLimitError(f"{joint} angle {angle} outside [{low}, {high}]")


def execute_move(pose):
    validate_pose(pose)
    time.sleep(0.05)
    with open("motion.log", "a") as fh:
        fh.write("move " + " ".join(f"{k}={v}" for k, v in pose.items()) + "\n")


def heartbeat(stop):
    while not stop.wait(0.02):
        pass


def main():
    elbow = 45 if sys.argv[1] == "ok" else 170
    pose = {"shoulder": 10, "elbow": elbow, "wrist": -30}
    stop = threading.Event()
    monitor = threading.Thread(target=heartbeat, args=(stop,), daemon=True)
    mover = threading.Thread(target=execute_move, args=(pose,), name="arm-mover")
    monitor.start()
    mover.start()
    mover.join(timeout=2)
    stop.set()
    monitor.join()
    print("DONE")


if __name__ == "__main__":
    main()
