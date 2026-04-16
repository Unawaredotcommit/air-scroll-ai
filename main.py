import cv2
import mediapipe as mp
import pyautogui

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

prev_y = None
smooth_y = None

SMOOTHING = 0.2
DEAD_ZONE = 10

while True:
    success, img = cap.read()
    if not success:
        continue

    img = cv2.flip(img, 1)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]

        h, w, _ = img.shape
        y = int(hand.landmark[8].y * h)  # index finger

        if smooth_y is None:
            smooth_y = y

        smooth_y = SMOOTHING * y + (1 - SMOOTHING) * smooth_y

        if prev_y is not None:
            dy = smooth_y - prev_y

            if abs(dy) > DEAD_ZONE:
                pyautogui.scroll(-int(dy * 2))

        prev_y = smooth_y

        mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    else:
        prev_y = None
        smooth_y = None

    cv2.imshow("Gesture Scroll (Stable)", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()