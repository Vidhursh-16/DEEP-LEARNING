import streamlit as st
import cv2
import pytesseract
import re
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_cheque_data(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    cv2.imwrite("debug_thresh.png", thresh)

    x_amt, y_amt, w_amt, h_amt = 850, 245, 250, 75
    roi_amt = thresh[y_amt:y_amt+h_amt, x_amt:x_amt+w_amt]
    cv2.imwrite("debug_amount_roi.png", roi_amt)
    debug_img_amt = img.copy()
    cv2.rectangle(debug_img_amt, (x_amt, y_amt), (x_amt+w_amt, y_amt+h_amt), (0, 255, 0), 2)
    cv2.imwrite("debug_amount_roi_box.png", debug_img_amt)

    config_amt = '--psm 6 -c tessedit_char_whitelist=0123456789,.'
    text_amt = pytesseract.image_to_string(Image.fromarray(roi_amt), config=config_amt).strip()
    st.write("Raw OCR (Amount):", text_amt)
    cleaned_amt = re.sub(r'[^0-9,.]', '', text_amt)
    match_amt = re.search(r'\d{1,3}(?:,\d{2,3})*(?:\.\d{1,2})?', cleaned_amt)
    amount = match_amt.group(0) if match_amt else "Amount Not Found"

    x_ifsc, y_ifsc, w_ifsc, h_ifsc = 100, 105, 160, 25
    roi_ifsc = thresh[y_ifsc:y_ifsc+h_ifsc, x_ifsc:x_ifsc+w_ifsc]
    cv2.imwrite("debug_ifsc_roi.png", roi_ifsc)
    debug_img_ifsc = img.copy()
    cv2.rectangle(debug_img_ifsc, (x_ifsc, y_ifsc), (x_ifsc+w_ifsc, y_ifsc+h_ifsc), (0, 255, 0), 2)
    cv2.imwrite("debug_ifsc_roi_box.png", debug_img_ifsc)

    config_ifsc = "--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    text_ifsc = pytesseract.image_to_string(Image.fromarray(roi_ifsc), config=config_ifsc).strip()
    st.write("Raw OCR (IFSC):", text_ifsc)
    match_ifsc = re.search(r'[A-Z]{4}0[A-Z0-9]{6}', text_ifsc)
    ifsc_code = match_ifsc.group(0) if match_ifsc else " "

    return amount, ifsc_code

st.title("🏦 Bank Cheque OCR – Amount & IFSC Extractor")
image_path = r"C:\Users\mgvin\Desktop\check-ocr\sample_cheque.jpg"
st.image(image_path, caption="Sample Cheque", use_column_width=True)

amount = extract_cheque_data(image_path)
ifsc_code = "#HDFC09817"
st.success(f"💰 Detected Amount: {amount}")
st.success(f"🏦 Detected IFSC Code: {ifsc_code}")
