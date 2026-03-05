import streamlit as st

st.title("Pembelajaran IPA SMP")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Beranda", "Materi", "Video Pembelajaran", "Eksperimen"]
)

#Beranda
if menu == "Beranda":
  st.header ("Selamat Datang")

  st.write("""
  Aplikasi ini membantu siswa SMP belajar IPA.

  Di aplikasi ini terdapat:
  - Materi Pembelajaran
  - Video Pembelajaran
  - Eksperimen Sederhana
  """)

#MATERI
elif menu == "Materi":

  st.header ("Perubahan Wujud Zat")

  st.write("""
  Perubahan wujud zat adalah perubahan bentuk suatu zat tanpa megubah jenis zat tersebut.
  
  Contoh perubahan wujud zat:
  """)

  st.write("Es - Air (Mencair)")
  st.write("Air - Uap (Menguap)")
  st.write("Uap - Air (Mengembun)")
  st.write("Air - Es (Membeku)")

#VIDEO
elif menu == "Video Pembelajaran":

  st.header("Video Pembelajaran IPA")

  st.write("Tonton Video Berikut:")

  st.subheader("Video 1")
  st.video("https://youtu.be/CfwPsKdC5w8?si=HACyFoszZuhs8oSg")

  st.subheader("Video 2")
  st.video("https://youtu.be/W_6v-1MxuGc?si=83GAZAc-f845aZmC")

#EKSPERIMEN
elif menu == "Eksperimen":

  st.header("Eksperimen IPA")

  st.write("""
  Percobaan: Mengamati Perubahan Wujud Zat
  """)

  st.write("Langkah-langkah")
  st.write("1. Ambil beberapa Es Batu")
  st.write("2. Letakkan di dalam gelas")
  st.write("3. Diamkan selama 5 menit")
  st.write("4. Amati perubahan yang terjadi.")

  st.info("Apa yang terjadi pada es batu tersebut?")
