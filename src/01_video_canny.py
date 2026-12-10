import cv2

VIDEO = "data/project_video.mp4"

cap = cv2.VideoCapture(VIDEO)  # deschide video-ul
if not cap.isOpened():
    raise SystemExit(f"Nu pot deschide {VIDEO}")

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print(f"Rezolutie: {w}x{h}, FPS: {cap.get(cv2.CAP_PROP_FPS):.0f}")

while True:
    ok, frame = cap.read()          # citeste un cadru (imagine BGR)
    if not ok:                      # s-a terminat video-ul
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  # alb-negru
    blur = cv2.GaussianBlur(gray, (5, 5), 0)        # scoate zgomotul
    edges = cv2.Canny(blur, 50, 150)                # gaseste marginile

    cv2.imshow("original", frame)
    cv2.imshow("margini (Canny)", edges)
    key = cv2.waitKey(25) & 0xFF
    if key == ord("q"):             # q = iesire
        break
    if key == ord("s"):             # s = salveaza cadrul curent
        cv2.imwrite("results/frame.png", frame)
        cv2.imwrite("results/edges.png", edges)
        print("Salvat in results/")

cap.release()
cv2.destroyAllWindows()