import cv2
import mediapipe as mp

mp_drawing = mp.solutions.drawing_utils

def draw_landmarks_only(img, results, img_height):
    annotated_img = img.copy()
    circle_radius = int(0.007 * img_height)
    point_spec = mp_drawing.DrawingSpec(color=(220, 100, 0), thickness=-1, circle_radius=circle_radius)
    mp_drawing.draw_landmarks(annotated_img,
                              landmark_list=results.pose_landmarks,
                              landmark_drawing_spec=point_spec)
    return annotated_img

def draw_landmarks_with_connections(img, results, img_height):
    annotated_img = img.copy()
    circle_radius = int(0.007 * img_height)
    point_spec = mp_drawing.DrawingSpec(color=(220, 100, 0), thickness=-1, circle_radius=circle_radius)
    line_spec = mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2)
    mp_drawing.draw_landmarks(annotated_img,
                              landmark_list=results.pose_landmarks,
                              connections=mp.solutions.pose.POSE_CONNECTIONS,
                              landmark_drawing_spec=point_spec,
                              connection_drawing_spec=line_spec)
    return annotated_img
