import cv2
import mediapipe as mp
import random
import numpy as np

# Fungsi untuk menggambar hati (love emoji) di OpenCV
def draw_heart(img, center, size, color):
    cx, cy = center
    r = size
    # Gambar dua lingkaran bagian atas hati
    cv2.circle(img, (int(cx - r/2), int(cy - r/4)), int(r/2), color, -1)
    cv2.circle(img, (int(cx + r/2), int(cy - r/4)), int(r/2), color, -1)
    # Gambar segitiga bagian bawah hati
    pts = np.array([
        [cx - r, cy],
        [cx + r, cy],
        [cx, cy + int(r * 1.3)]
    ], np.int32)
    cv2.fillPoly(img, [pts], color)

# Inisialisasi MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,         # Cukup deteksi 1 tangan saja
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# List untuk menyimpan partikel hati
hearts = []

# Inisialisasi Kamera (0 adalah ID webcam bawaan)
print("Membuka kamera...")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Mencoba membuka kamera tanpa CAP_DSHOW...")
    cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Tidak dapat membuka kamera sama sekali.")
else:
    # Set resolusi ke 1280x720 (HD)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    actual_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    actual_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    print(f"Kamera berhasil dibuka! Resolusi diatur ke: {int(actual_width)}x{int(actual_height)}")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Gagal mengakses/membaca frame dari kamera.")
        break

    # Balikkan gambar secara horizontal (efek cermin)
    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    # MediaPipe membutuhkan format warna RGB, sedangkan OpenCV menggunakan BGR
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    is_peace = False

    # Jika ada tangan yang terdeteksi
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Gambar titik-titik tangan di layar (opsional, untuk debugging)
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Ambil koordinat Y dari titik-titik penting
            # MediaPipe mengembalikan nilai ternormalisasi (0.0 - 1.0), jadi kita kalikan dengan tinggi gambar (h)
            y_thumb_tip = hand_landmarks.landmark[4].y
            y_index_tip = hand_landmarks.landmark[8].y
            y_index_pip = hand_landmarks.landmark[6].y
            y_middle_tip = hand_landmarks.landmark[12].y
            y_middle_pip = hand_landmarks.landmark[10].y
            y_ring_tip = hand_landmarks.landmark[16].y
            y_ring_pip = hand_landmarks.landmark[14].y
            y_pinky_tip = hand_landmarks.landmark[20].y
            y_pinky_pip = hand_landmarks.landmark[18].y

            # Logika Pose Peace:
            # Telunjuk & Tengah TERBUKA (tip < pip) DAN Manis & Kelingking TERTUTUP (tip > pip)
            if (y_index_tip < y_index_pip) and (y_middle_tip < y_middle_pip) and \
               (y_ring_tip > y_ring_pip) and (y_pinky_tip > y_pinky_pip):
                is_peace = True

    # Jika pose peace terdeteksi, blur seluruh frame dan tambahkan emot love
    if is_peace:
        # GaussianBlur(gambar, (ukuran_kernel), sigmaX). Ukuran kernel harus ganjil, makin besar makin blur.
        frame = cv2.GaussianBlur(frame, (99, 99), 0)
        
        # Buat overlay transparan untuk menggambar hati
        overlay = frame.copy()
        
        # Tambahkan hati baru secara acak di bawah layar (lebih banyak dan lebih sering)
        if len(hearts) < 65 and random.random() < 0.6:
            for _ in range(random.randint(1, 3)):
                hearts.append({
                    'x': random.randint(50, w - 50),
                    'y': h + 30,
                    'speed': random.randint(12, 22), # Kecepatan melayang dipercepat
                    'size': random.randint(15, 35),
                    # Variasi warna pink/merah
                    'color': (random.randint(80, 150), random.randint(80, 150), random.randint(220, 255))
                })
            
        # Gambar semua hati ke overlay dan update posisinya
        for heart in hearts[:]:
            draw_heart(overlay, (heart['x'], heart['y']), heart['size'], heart['color'])
            heart['y'] -= heart['speed']
            # Hapus hati yang sudah melayang keluar layar atas
            if heart['y'] < -50:
                hearts.remove(heart)
                
        # Gabungkan overlay transparan dengan frame utama
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, dst=frame)
        
        cv2.putText(frame, "STATUS: BLURRED (Peace Sign)", (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    else:
        # Bersihkan list jika pose bukan peace agar partikel ter-reset
        hearts.clear()
        cv2.putText(frame, "STATUS: CLEAR", (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Tampilkan hasil ke layar
    cv2.imshow('Peace Gesture Blur', frame)

    # Keluar dari program jika menekan tombol 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()