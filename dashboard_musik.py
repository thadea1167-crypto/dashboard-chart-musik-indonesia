import pandas as pd
import plotly.express as px
import streamlit as st
st.set_page_config(layout="wide")
st.title("Dashboard Tren Musik 2006 vs 2026")

# Memanggil datanya
df_2026 = pd.read_csv("regional-id-daily-2026-10-11.csv")
df_2006 = pd.read_csv("chart_musik_2006_dengan_genre.csv")

# Memotong data menjadi 100
df_2026_100 = df_2026.head(100)

# Penyelarasan nama kolom
df_2006 = df_2006.rename(columns={
    'Artis/Band': 'Artis',
    'Judul Lagu': 'Judul'
    })

df_2026_100 = df_2026_100.rename(columns={
    'artist_names': 'Artis',
    'track_name': 'Judul'
    })

# Penambahan kolom tahun
df_2006['Tahun'] = 2006
df_2026_100['Tahun'] = 2026



# Daftar penyanyi barat atau lokal pada tahun 2026
artis_barat = ['Katy Perry', 'The 1975', 'Shawn Mendes', 'Bruno Mars', 'Backstreet Boys', 'Bleachers', 'Alex Crichton', 'Olivia Rodrigo', 'SIENNA SPIRO', 'Justin Bieber', 'The Script', 'Mac Miller', 'sombr', 'Maroon 5']

# Membuat fungsi penetu
def tentukan_kategori(nama_artis):
    for barat in artis_barat:
        if barat.lower() in str(nama_artis).lower():
            return 'Barat'
    return 'Lokal'

df_2026_100['Kategori'] = df_2026_100['Artis'].apply(tentukan_kategori)

# Menggabungkan kedua df
df_mix = pd.concat([df_2006, df_2026_100], ignore_index=True)

# Mengubah hasil groupy menjadi DataFrame rapi
df_lokal_barat = df_mix.groupby(['Tahun','Kategori']).size().reset_index(name='Jumlah')

# Mengubah tipe data tahun menjadi teks (str)
df_lokal_barat['Tahun'] = df_lokal_barat['Tahun'].astype(str)

# Menyajikan diagram
fig = px.bar(df_lokal_barat,
             x='Kategori',
             y='Jumlah',
             color='Tahun',
             barmode='group',
             template='plotly',
             title='Perbandingan Musik Lokal vs Barat (2006 vs 2026)'
             )

# Penyederhanaan pengelompokan genre

def kelompokan_genre(genre):
    teks = str(genre).lower()
    if 'emo' in teks or 'punk' in teks:
        return 'Emo / Pop-Punk'
    elif 'rock' in teks or 'metal' in teks or 'hardcore' in teks:
        return 'Rock / Alternative'
    elif 'indie' in teks or 'folk' in teks or 'acoustic' in teks:
        return 'Indie / Folk'
    elif 'pop' in teks or 'ballad' in teks:
        return 'Pop'
    else:
        return 'R&B / Hip-Hop / Lainnya'

# Merapikan genre data 2006 dengan fungsi sebelumnya
df_2006['Genre'] = df_2006['Genre'].apply(kelompokan_genre)

# Menngisi genre data 2026 berdasarkan patokan artis
artis_rock_indie = ['Hindia', '.Feast', 'Sheila On 7', 'The 1975', 'Bleachers']

def tebak_genre_2026(nama_artis):
    for artis in artis_rock_indie:
        if artis.lower() in str(nama_artis).lower():
            return 'Rock / Alternative'
    return 'Pop'

df_2026_100['Genre'] = df_2026_100['Artis'].apply(tebak_genre_2026)

# Menggabungkan ulang kedua tabel ke df_mix
df_mix = pd.concat([df_2006, df_2026_100], ignore_index=True)

df_lokal_barat = df_mix.groupby(['Tahun', 'Kategori']).size().reset_index(name='Jumlah')

# Penyajian data genre
df_genre = df_mix.groupby(['Tahun', 'Genre']).size().reset_index(name='Jumlah')
df_genre['Tahun'] = df_genre['Tahun'].astype(str)

fig_genre = px.bar(
    df_genre,
    x='Genre',
    y='Jumlah',
    color='Tahun',
    barmode='group',
    template='plotly',
    title='Perbandingan Genre Musik top 100 (2006 dan 2026)'
)

# st.metric
lokal_2026 = len(df_2026_100[df_2026_100['Kategori'] == 'Lokal'])
lokal_2006 = len(df_2006[df_2006['Kategori'] == 'Lokal'])

m1, m2 = st.columns(2)

with m1:
    st.metric(
        label="Lagu Lokal Top 100 (2026)",
        value=f"{lokal_2026} Lagu",
        delta=f"{lokal_2026 - lokal_2006} dari 2006"
    )
    
genre_2026 = len(df_2026_100[df_2026_100['Genre'] == 'Pop'])
genre_2006 = len(df_2006[df_2006['Genre'] == 'Pop'])

with m2:
    st.metric(
        label="Lagu Pop Top 100 (2026)",
        value=f"{genre_2026} Lagu",
        delta=f"{genre_2026 - genre_2006} dari 2006"
    )

# Mengatur ukuran font    
fig.update_layout(font=dict(size=20), title_font_size=26)
fig_genre.update_layout(font=dict(size=20), title_font_size=26)
fig.update_xaxes(
    tickfont=dict(size=16),
    title_font=dict(size=18)
    )
fig_genre.update_xaxes(
    tickfont=dict(size=16),
    title_font=dict(size=18)
    )
fig.update_yaxes(
    tickfont=dict(size=16),
    title_font=dict(size=18)
    )
fig_genre.update_yaxes(
    tickfont=dict(size=16),
    title_font=dict(size=18)
    )
    
kol1, kol2 = st.columns(2)

with kol1:
    st.plotly_chart(fig, use_container_width=True)
    
with kol2:
    st.plotly_chart(fig_genre, use_container_width=True)
    
# Disclaimer
st.caption("*Untuk yang 2006 tidak 100% akurat akibat sukarnya data dari tahun 2006")
    
# Menyaring kolom Genre 
st.divider()
st.subheader("Eksplorasi Daftar Lagu")
genre_pilihan = st.selectbox("Pilih Genre:", df_mix['Genre'].unique())
df_tampil = df_mix[df_mix['Genre'] == genre_pilihan]
st.dataframe(df_tampil[['Tahun', 'Artis', 'Judul', 'Kategori']])

    

    