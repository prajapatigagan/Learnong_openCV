import cv2

# Read input video
cap = cv2.VideoCapture('Videos.mp4')

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create Video Writer
fourcc = cv2.VideoWriter_fourcc(*'XVID')

out = cv2.VideoWriter(
    'output.avi',
    fourcc,
    20.0,
    (width, height)
)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Write frame into output video
    out.write(frame)

    # Display video
    cv2.imshow('Video Feed', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()