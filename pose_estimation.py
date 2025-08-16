import cv2
import os
from utils.draw_utils import draw_landmarks_only, draw_landmarks_with_connections
from utils.pose_utils import get_pose_results, get_hip_coordinates

# Input and output paths
input_path = "input/yoga.jpg"
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# Read the input image
img = cv2.imread(input_path)
img_name = os.path.splitext(os.path.basename(input_path))[0]
img_height, img_width = img.shape[:2]

# Display original image
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Get pose results
results, mp_pose = get_pose_results(img)

# Draw landmarks only
landmark_img = draw_landmarks_only(img, results, img_height)
landmark_path = os.path.join(output_dir, f"output_landmarks_{img_name}.png")
cv2.imwrite(landmark_path, landmark_img)
cv2.imshow('Landmarks Only', landmark_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Draw landmarks with connections
fullpose_img = draw_landmarks_with_connections(img, results, img_height)
fullpose_path = os.path.join(output_dir, f"output_fullpose_{img_name}.png")
cv2.imwrite(fullpose_path, fullpose_img)
cv2.imshow('Landmarks + Connections', fullpose_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Get hip coordinates
r_hip, l_hip = get_hip_coordinates(results, mp_pose, img_width, img_height)
print(f"Right hip coordinates: {r_hip}")
print(f"Left hip coordinates : {l_hip}")
