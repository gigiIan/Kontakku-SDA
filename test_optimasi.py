"""Pengujian tambahan untuk optimasi pada update_contact dengan nomor tetap."""
import unittest
from manajemen_kontak import ContactLinkedList


class TestOptimasiPertemuan15(unittest.TestCase):
    def setUp(self):
        self.book = ContactLinkedList()
        self.book.add_contact('Andi', '081234567890', 'andi@example.com', 'Teman')
        self.book.add_contact('Budi', '082345678901', 'budi@example.com', 'Kerja')

    def test_53_nomor_tetap_tidak_memanggil_cari_duplikat_kedua(self):
        real_search = self.book.find_by_phone
        calls = []
        def spy(phone):
            calls.append(phone)
            return real_search(phone)
        self.book.find_by_phone = spy
        success = self.book.update_contact('081234567890', 'Andi Baru', '081234567890', 'baru@example.com', 'Kerja')
        self.assertTrue(success)
        self.assertEqual(calls, ['081234567890'])
        self.assertEqual(real_search('081234567890').name, 'Andi Baru')

    def test_54_nomor_baru_unik_diterima(self):
        self.assertTrue(self.book.update_contact('081234567890', 'Andi', '087777777777', 'andi@example.com', 'Teman'))
        self.assertIsNone(self.book.find_by_phone('081234567890'))
        self.assertEqual(self.book.find_by_phone('087777777777').name, 'Andi')

    def test_55_nomor_baru_duplikat_ditolak(self):
        with self.assertRaisesRegex(ValueError, 'sudah digunakan'):
            self.book.update_contact('081234567890', 'Andi', '082345678901', 'andi@example.com', 'Teman')
        self.assertIsNotNone(self.book.find_by_phone('081234567890'))
        self.assertEqual(self.book.find_by_phone('082345678901').name, 'Budi')

if __name__ == '__main__': unittest.main()
