KELOMPOK 4 - PERTEMUAN 15
Sistem Manajemen Kontak Menggunakan Singly Linked List

DOKUMEN
- Laporan_Pertemuan_15_Tahap_11_12_13.docx : laporan editable.
- Laporan_Pertemuan_15_Tahap_11_12_13.pdf  : versi baca.

PROGRAM
- manajemen_kontak.py         : versi optimasi (jalankan file ini).
- manajemen_kontak_baseline.py: salinan versi Pertemuan 14 untuk pembanding.
- manajemen_kontak_optimasi.py: salinan bernama khusus versi optimasi.

PENGUJIAN
- test_manajemen_kontak.py : 34 pengujian regresi.
- test_pertemuan14.py      : 18 pengujian Pertemuan 14.
- test_optimasi.py         : 3 pengujian baru, total 55.
- hasil_testing_55.txt    : hasil 55/55 lulus.
- hasil_regresi_baseline.txt : hasil 52/52 lulus.
- benchmark_optimasi.py   : eksperimen pengukuran waktu.
- hasil_benchmark_optimasi.txt : hasil pengukuran di lingkungan pengembangan.

CARA JALANKAN (Windows VS Code)
1) py manajemen_kontak.py
2) py -m unittest -v test_manajemen_kontak.py test_pertemuan14.py test_optimasi.py
3) py benchmark_optimasi.py

PERINGATAN AKADEMIK
- Rancangan Tahap 4-6 sudah pernah dibahas berbantuan AI; jangan klaim
  seluruhnya merupakan kode mandiri mahasiswa.
- Belum tersedia berkas source code Linked List yang ditulis mahasiswa
  tanpa bantuan AI. Perbandingan Tahap 12 saat ini rancangan awal vs kode AI.
- Angka benchmark diukur pada Python 3.13.5 Linux dan dapat berbeda
  pada PC mahasiswa. Ulangi pengukuran sendiri untuk bukti laboratorium.
- Optimasi hanya melewati cek duplikasi kedua bila nomor tidak berubah.
  Performa worst-case masih O(n), bukan O(1).
