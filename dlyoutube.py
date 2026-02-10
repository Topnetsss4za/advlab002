import yt_dlp

def download_youtube_video(url):
    # กำหนดค่า Options สำหรับการดาวน์โหลด
    ydl_opts = {
        # 'best' จะเลือกไฟล์วิดีโอที่มีความละเอียดสูงสุดที่มีทั้งภาพและเสียง
        'format': 'bestvideo+bestaudio/best',
        # กำหนดชื่อไฟล์ output (ใช้ชื่อวิดีโอเป็นชื่อไฟล์)
        'outtmpl': '%(title)s.%(ext)s',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"กำลังเริ่มดาวน์โหลด: {url}")
            ydl.download([url])
            print("\nดาวน์โหลดเสร็จสมบูรณ์แล้ว!")
    except Exception as e:
        print(f"เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    video_url = input("วาง URL ของ YouTube ที่ต้องการดาวน์โหลด: ")
    download_youtube_video(video_url)