import streamlit as st
import time

# --- Sayfa Ayarları ---
st.set_page_config(page_title="Eldeli Toplama", page_icon="🧮")

# --- CSS ile Özel Tasarım (Kutucukları dikey hizalamak için) ---
st.markdown("""
<style>
    .big-font { font-size:40px !important; font-family: 'Courier New', monospace; font-weight: bold; }
    .carry-box { 
        border: 2px solid orange; 
        background-color: #ffeaa7; 
        color: red; 
        font-size: 25px; 
        font-weight: bold; 
        text-align: center; 
        width: 40px; 
        height: 40px; 
        margin: auto;
        border-radius: 5px;
    }
    .number-box { text-align: center; font-size: 40px; font-weight: bold; font-family: 'Courier New'; }
    .stButton>button { width: 100%; background-color: #6c5ce7; color: white; font-weight: bold;}
</style>
""", unsafe_allow_html=True)

# --- Session State (Hafıza) Tanımlamaları ---
# Streamlit her tıklamada sayfayı yenilediği için verileri burada saklıyoruz.
if 'step' not in st.session_state: st.session_state.step = 0
if 'q_s1' not in st.session_state: st.session_state.q_s1 = 0
if 'q_s2' not in st.session_state: st.session_state.q_s2 = 0
if 'elde_var' not in st.session_state: st.session_state.elde_var = False
if 'birler_sonuc' not in st.session_state: st.session_state.birler_sonuc = ""
if 'onlar_sonuc' not in st.session_state: st.session_state.onlar_sonuc = ""
if 'mesaj' not in st.session_state: st.session_state.mesaj = "Sayıları girip 'Soruyu Hazırla'ya basın."
if 'mesaj_turu' not in st.session_state: st.session_state.mesaj_turu = "info"

# --- Fonksiyonlar ---
def soruyu_hazirla():
    try:
        if s1_input < 10 or s2_input < 10:
            st.warning("Lütfen iki basamaklı sayılar seçiniz.")
            return
        
        st.session_state.q_s1 = s1_input
        st.session_state.q_s2 = s2_input
        st.session_state.step = 1
        st.session_state.elde_var = False
        st.session_state.birler_sonuc = "" # Kutuları temizle
        st.session_state.onlar_sonuc = ""
        st.session_state.mesaj = "Önce BİRLER basamağını topla ve kutuya yaz."
        st.session_state.mesaj_turu = "info"
        
    except:
        st.error("Hata oluştu.")

def kontrol_birler():
    girilen = st.session_state.input_birler
    gercek_birler = (st.session_state.q_s1 % 10) + (st.session_state.q_s2 % 10)
    
    if girilen == gercek_birler:
        # Doğru
        if gercek_birler >= 10:
            st.session_state.elde_var = True
            st.session_state.birler_sonuc = str(gercek_birler % 10) # Sadece birler basamağını tut
            st.session_state.mesaj = f"Harika! {gercek_birler} buldun. 2'yi yazdık, 1 ELDEYİ yukarı gönderdik!"
            st.session_state.mesaj_turu = "success"
        else:
            st.session_state.elde_var = False
            st.session_state.birler_sonuc = str(gercek_birler)
            st.session_state.mesaj = "Doğru! Şimdi ONLAR basamağına geç."
            st.session_state.mesaj_turu = "success"
            
        st.session_state.step = 2
    else:
        st.session_state.mesaj = "Yanlış oldu, tekrar dene."
        st.session_state.mesaj_turu = "error"

def kontrol_onlar():
    girilen = st.session_state.input_onlar
    elde = 1 if st.session_state.elde_var else 0
    gercek_onlar = (st.session_state.q_s1 // 10) + (st.session_state.q_s2 // 10) + elde
    
    if girilen == gercek_onlar:
        st.session_state.onlar_sonuc = str(gercek_onlar)
        st.session_state.mesaj = "TEBRİKLER! İŞLEMİ TAMAMLADIN! 🎉"
        st.session_state.mesaj_turu = "success"
        st.session_state.step = 3 # Bitiş
        st.balloons() # Ekrana balonlar yağdırır (Alkış yerine görsel şölen)
    else:
        msg = "Dikkat! Sayıları ve "
        if st.session_state.elde_var: msg += "eldeyi "
        msg += "unutma."
        st.session_state.mesaj = msg
        st.session_state.mesaj_turu = "error"

# --- Arayüz Tasarımı ---

st.title("🧮 Eldeli Toplama Öğreticisi")

# Adım 0: Giriş Ekranı (Sidebar'a alalım ki temiz dursun)
with st.sidebar:
    st.header("Öğretmen Paneli")
    s1_input = st.number_input("1. Sayı", min_value=10, max_value=99, value=28)
    s2_input = st.number_input("2. Sayı", min_value=10, max_value=99, value=14)
    if st.button("Soruyu Hazırla / Sıfırla"):
        soruyu_hazirla()

# Görsel Alan (Kolonlar ile dikey toplama düzeni)
col1, col2, col3, col4 = st.columns([1, 2, 2, 2])

# Satır 0: Elde Kutusu
with col2:
    if st.session_state.elde_var:
        st.markdown('<div class="carry-box">1</div>', unsafe_allow_html=True)
    else:
        st.write("") # Boşluk

# Satır 1: Birinci Sayı
with col1: st.write("")
with col2: st.markdown(f'<div class="number-box">{st.session_state.q_s1 // 10}</div>', unsafe_allow_html=True)
with col3: st.markdown(f'<div class="number-box">{st.session_state.q_s1 % 10}</div>', unsafe_allow_html=True)

# Satır 2: İkinci Sayı ve Artı
with col1: st.markdown('<div class="number-box">+</div>', unsafe_allow_html=True)
with col2: st.markdown(f'<div class="number-box">{st.session_state.q_s2 // 10}</div>', unsafe_allow_html=True)
with col3: st.markdown(f'<div class="number-box">{st.session_state.q_s2 % 10}</div>', unsafe_allow_html=True)

st.markdown("---") # Çizgi

# Satır 3: Cevap Alanları (Inputlar)
c_col1, c_col2, c_col3, c_col4 = st.columns([1, 2, 2, 2])

# Eğer işlem bittiyse sonuçları göster, bitmediyse input göster
if st.session_state.step == 3:
    with c_col2: st.markdown(f'<div class="number-box" style="color:green">{st.session_state.onlar_sonuc}</div>', unsafe_allow_html=True)
    with c_col3: st.markdown(f'<div class="number-box" style="color:green">{st.session_state.birler_sonuc}</div>', unsafe_allow_html=True)
    if st.button("Yeni Soru"):
        st.session_state.step = 0

elif st.session_state.step == 1:
    # Sadece Birler Basamağı Aktif
    with c_col2: st.write("")
    with c_col3: 
        st.number_input("Birler", min_value=0, max_value=19, key="input_birler", label_visibility="collapsed")
        st.button("Kontrol Et (Birler)", on_click=kontrol_birler)

elif st.session_state.step == 2:
    # Birler bitmiş (sabit göster), Onlar Aktif
    with c_col2: 
        st.number_input("Onlar", min_value=0, max_value=19, key="input_onlar", label_visibility="collapsed")
        st.button("Kontrol Et (Onlar)", on_click=kontrol_onlar)
    with c_col3: 
        st.markdown(f'<div class="number-box" style="color:green">{st.session_state.birler_sonuc}</div>', unsafe_allow_html=True)

# --- Mesaj Kutusu ---
if st.session_state.mesaj_turu == "error":
    st.error(st.session_state.mesaj)
elif st.session_state.mesaj_turu == "success":
    st.success(st.session_state.mesaj)
else:
    st.info(st.session_state.mesaj)