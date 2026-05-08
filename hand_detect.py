import cv2
import mediapipe as mp
import pyautogui
import math

# ----------------------------
# Setup
# ----------------------------
cap = cv2.VideoCapture(0)

hands_detector = mp.solutions.hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

draw = mp.solutions.drawing_utils

screen_width, screen_height = pyautogui.size()

prev_x, prev_y = 0, 0
smoothening = 2

click_cooldown = 0

# ----------------------------
# Helper Functions
# ----------------------------
def get_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def finger_up(tip_y, lower_y):
    return tip_y < lower_y


# ----------------------------
# Main Loop
# ----------------------------
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands_detector.process(rgb)

    if result.multi_hand_landmarks:

        for hand_index, hand in enumerate(result.multi_hand_landmarks):

            handedness = result.multi_handedness[hand_index]

            hand_label = handedness.classification[0].label

            # Only track RIGHT hand
            if hand_label != "Right":
                continue

            draw.draw_landmarks(frame, hand)

            lm = hand.landmark

            coords = {}

            # ----------------------------
            # Get Coordinates
            # ----------------------------
            for id, landmark in enumerate(lm):

                x = int(landmark.x * w)
                y = int(landmark.y * h)

                coords[id] = (x, y)

            # Finger Tips
            thumb = coords[4]
            index = coords[8]
            middle = coords[12]
            ring = coords[16]
            pinky = coords[20]

            # Lower joints
            index_lower = coords[6]
            middle_lower = coords[10]
            ring_lower = coords[14]
            pinky_lower = coords[18]

            # ----------------------------
            # Detect Fingers Up
            # ----------------------------
            index_up = finger_up(index[1], index_lower[1])
            middle_up = finger_up(middle[1], middle_lower[1])
            ring_up = finger_up(ring[1], ring_lower[1])
            pinky_up = finger_up(pinky[1], pinky_lower[1])

            # ----------------------------
            # MOVE MOUSE
            # Only index finger up
            # ----------------------------
            if index_up and not middle_up and not ring_up and not pinky_up:

                screen_x = screen_width / w * index[0]
                screen_y = screen_height / h * index[1]

                curr_x = prev_x + (screen_x - prev_x) / smoothening
                curr_y = prev_y + (screen_y - prev_y) / smoothening

                pyautogui.moveTo(curr_x, curr_y)

                prev_x, prev_y = curr_x, curr_y

                cv2.putText(frame, "MOVE", (20, 50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0, 255, 0), 2)

            # ----------------------------
            # LEFT CLICK
            # Index + Thumb pinch
            # ----------------------------
            pinch_distance = get_distance(index, thumb)

            if index_up and not middle_up:

                if pinch_distance < 25 and click_cooldown == 0:

                    pyautogui.click()

                    click_cooldown = 20

                    cv2.putText(frame, "LEFT CLICK", (20, 100),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                1, (0, 0, 255), 2)

            # ----------------------------
            # RIGHT CLICK
            # Index + Middle pinch
            # ----------------------------
            right_distance = get_distance(index, middle)

            if index_up and middle_up:

                if right_distance < 20 and click_cooldown == 0:

                    pyautogui.rightClick()

                    click_cooldown = 20

                    cv2.putText(frame, "RIGHT CLICK", (20, 150),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                1, (255, 0, 0), 2)

            # ----------------------------
            # SCROLL MODE
            # Index + Middle Up
            # ----------------------------
            if index_up and middle_up and not ring_up:

                if index[1] < middle[1] - 40:
                    pyautogui.scroll(40)

                elif index[1] > middle[1] + 40:
                    pyautogui.scroll(-40)

                cv2.putText(frame, "SCROLL", (20, 200),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (255, 255, 0), 2)

    # Reduce cooldown
    if click_cooldown > 0:
        click_cooldown -= 1

    cv2.imshow("Gesture Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ----------------------------
# Cleanup
# ----------------------------
cap.release()
cv2.destroyAllWindows()