import mediapipe as mp

mp_pose = mp.solutions.pose

def get_pose_results(img):
    with mp_pose.Pose(static_image_mode=True) as pose:
        results = pose.process(img)
    return results, mp_pose

def get_hip_coordinates(results, mp_pose, img_width, img_height):
    r_hip = (
        int(results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP].x * img_width),
        int(results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP].y * img_height)
    )
    l_hip = (
        int(results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_HIP].x * img_width),
        int(results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_HIP].y * img_height)
    )
    return r_hip, l_hip
