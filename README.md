# Praktikum Teori Graf — Kelompok C05

Repositori ini berisi tugas praktikum mata kuliah **Teori Graf (Kelas C)**. Ada dua program Python. Keduanya menyelesaikan masalah algoritma klasik yang bisa dimodelkan sebagai graf:

| No | Modul | Masalah | Pendekatan | File |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Tree | Largest Monotonically Increasing Subsequence (LMIS) | Dynamic Programming + *backtracking* pointer | [`02-Tree/LMIS.py`](02-Tree/LMIS.py) |
| 2 | Traversal | The Knight's Tour (Open & Closed) | DFS *backtracking* + heuristik Warnsdorff | [`03-Traversal/theknightstour.py`](03-Traversal/theknightstour.py) |

---

## Anggota Kelompok

| Nama | NRP |
| :--- | :-: |
| Dimas Maulana Putra | 5025251108 |
| Rayyan Aura Rahman | 5025251115 |
| Salsabila Hana Adniah | 5025251191 |

---

## Struktur Repositori

```
Teori-Graf-C_Praktikum/
├── 02-Tree/
│   └── LMIS.py               # Largest Monotonically Increasing Subsequence
├── 03-Traversal/
│   └── theknightstour.py     # Knight's Tour + visualisasi rute
└── README.md
```

---

## Persyaratan

- **Python 3.8+**
- **matplotlib** (hanya untuk Knight's Tour, dipakai untuk membuat gambar rute)

```bash
pip install matplotlib
```

---

## 1. Largest Monotonically Increasing Subsequence (LMIS)

### Deskripsi Masalah

Diberikan sebuah barisan bilangan. Cari **subsekuens terpanjang** yang nilainya **naik terus** (*strictly increasing*). Elemen subsekuens tidak harus bersebelahan, tetapi urutannya harus sama dengan urutan di barisan asli.

Contoh: dari `[10, 22, 9, 33, 21, 50, 41, 60]`, LMIS-nya adalah `[10, 22, 33, 50, 60]` dengan panjang **5**.

### Kaitan dengan Teori Graf

Setiap elemen barisan bisa dianggap sebagai simpul. Busur berarah `j → i` dibuat jika `j < i` dan `arr[j] < arr[i]`. Hasilnya adalah sebuah DAG (*Directed Acyclic Graph*). LMIS sama dengan **lintasan terpanjang** pada DAG tersebut. Array `prev` menyimpan simpul sebelumnya pada lintasan, sehingga bersama-sama membentuk sebuah **pohon (tree)** yang dipakai untuk merekonstruksi jawaban.

### Cara Kerja Algoritma

1. `dp[i]` menyimpan panjang LMIS yang **berakhir** di indeks `i`. Nilai awalnya `1` untuk semua `i`.
2. Untuk setiap `i`, periksa semua `j < i`. Jika `arr[j] < arr[i]` dan `dp[j] + 1 > dp[i]`, perbarui `dp[i] = dp[j] + 1` dan catat `prev[i] = j`.
3. Panjang LMIS adalah `max(dp)`.
4. Telusuri balik dari indeks dengan `dp` terbesar mengikuti `prev` sampai bertemu `-1`, lalu balik urutannya.

**Kompleksitas:** waktu `O(n²)`, memori `O(n)`.

### Cara Menjalankan

```bash
python 02-Tree/LMIS.py
```

Program akan meminta input berupa deret angka yang dipisahkan spasi. Tekan **Enter** tanpa mengetik apa pun untuk memakai data contoh.

### Contoh Output

```
Masukkan deret angka (pisahkan spasi, Enter untuk contoh):
Deret Awal  : [10, 22, 9, 33, 21, 50, 41, 60]
Panjang LMIS: 5
Subsekuens  : [10, 22, 33, 50, 60]
```

> **Catatan:** jika ada beberapa subsekuens dengan panjang maksimum yang sama, program menampilkan yang berakhir di indeks paling awal.

---

## 2. The Knight's Tour

### Deskripsi Masalah

Bidak kuda (*knight*) diletakkan di sebuah kotak pada papan catur **8 × 8**. Kuda harus mengunjungi **setiap kotak tepat satu kali** dengan langkah kuda yang sah (bentuk huruf "L").

Program menangani dua skenario:

- **Open Tour** — perjalanan boleh berakhir di kotak mana saja setelah 64 kotak dikunjungi.
- **Closed Tour** — kotak terakhir harus bisa **menyerang kotak awal** (berjarak satu langkah kuda), sehingga rute membentuk siklus.

### Kaitan dengan Teori Graf

Setiap kotak papan adalah simpul. Dua simpul terhubung jika kuda bisa berpindah di antara keduanya dalam satu langkah. Pada graf ini:

- **Open tour** = mencari **lintasan Hamilton** (*Hamiltonian path*).
- **Closed tour** = mencari **sirkuit Hamilton** (*Hamiltonian cycle*).

### Cara Kerja Algoritma

1. **DFS + backtracking** — dari kotak sekarang, coba setiap langkah yang belum dikunjungi. Jika buntu, mundur dan coba langkah lain.
2. **Heuristik Warnsdorff** — kandidat langkah diurutkan dari yang punya **jumlah langkah lanjutan paling sedikit**. Kotak yang "sulit dijangkau" dikunjungi lebih dulu, sehingga pencarian jauh lebih cepat.
3. **Pengacakan + restart** — kandidat diacak sebelum diurutkan, untuk memecah seri. Setiap percobaan dibatasi 200.000 langkah. Jika gagal, program mencoba lagi (maksimal 500 kali) dengan urutan acak berbeda.
4. Untuk *closed tour*, lintasan hanya diterima jika kotak terakhir menyerang kotak awal.

### Cara Menjalankan

```bash
# Default: papan 8x8, mulai di (0, 0), cari open dan closed tour
python 03-Traversal/theknightstour.py

# Contoh dengan opsi
python 03-Traversal/theknightstour.py --start 3 4 --mode closed --seed 42
```

| Opsi | Keterangan | Default |
| :--- | :--- | :--- |
| `--n N` | Ukuran papan `N × N` | `8` |
| `--start ROW COL` | Kotak awal (indeks mulai dari 0) | `0 0` |
| `--mode {open,closed,both}` | Jenis tour yang dicari | `both` |
| `--seed S` | *Seed* acak agar hasil bisa diulang | acak |

### Output

1. **Papan bernomor** di terminal. Angka menunjukkan urutan kunjungan (1 = kotak awal, 64 = kotak terakhir).
2. **Keterangan** kotak terakhir dan apakah kotak itu menyerang kotak awal.
3. **Gambar rute** berformat PNG di folder tempat program dijalankan:  
<img width="838" height="875" alt="image" src="https://github.com/user-attachments/assets/1fff34f3-447d-4b99-b0e9-fb13cdbb3efb" />


   Pada gambar, titik hitam menandai kotak awal, panah menandai langkah terakhir, dan garis putus-putus merah (khusus closed tour) menunjukkan langkah penutup kembali ke kotak awal.

### Contoh Output (`--seed 42`)

```
=== OPEN TOUR (mulai di (0, 0)) ===
 1  4 35 20 47  6 43 22
34 19  2  5 42 21 46  7
 3 36 41 48 39 64 23 44
18 33 38 61 52 45  8 63
37 14 49 40 59 62 53 24
32 17 60 51 54 27 58  9
13 50 15 30 11 56 25 28
16 31 12 55 26 29 10 57
Berakhir di: (2, 5) | menyerang kotak awal: False
Gambar rute disimpan ke knights_tour_open.png

=== CLOSED TOUR (mulai di (0, 0)) ===
 1 48 15 24 61 28 13 26
16 23 64 47 14 25 62 29
49  2 45 54 63 60 27 12
22 17 52 57 46 55 30 59
 3 50 21 44 53 58 11 34
18 39 42 51 56 33  8 31
41  4 37 20 43  6 35 10
38 19 40  5 36  9 32  7
Berakhir di: (1, 2) | menyerang kotak awal: True
Gambar rute disimpan ke knights_tour_closed.png
```

> **Catatan:** untuk ukuran papan ganjil (misalnya `--n 5`), *closed tour* tidak mungkin ada. Program akan menampilkan pesan bahwa tour tidak ditemukan.
