import cv2
img = cv2.imread(r"C:\Users\mgvin\Desktop\check-ocr\sample_cheque.jpg")
r = cv2.selectROI("Select Amount ROI", img)
print(r)  # prints (x, y, w, h)
cv2.destroyAllWindows()
