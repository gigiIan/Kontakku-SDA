"""Sistem Manajemen Kontak - Kelompok 4 (Singly Linked List).

Lima operasi: tambah, hapus, ubah, cari, tampilkan.
Pilihan kategori Lainnya meminta nama kategori buatan pengguna.
Untuk menjalankan: python manajemen_kontak.py

"""

from __future__ import annotations

import re
from typing import Iterator, Optional


class ContactNode:
    """Satu kontak dan referensi ke node berikutnya."""

    def __init__(self, name: str, phone: str, email: str, category: str):
        self.name = name
        self.phone = phone
        self.email = email
        self.category = category
        self.next: Optional[ContactNode] = None


class ContactLinkedList:
    """Kontak disimpan dalam Singly Linked List; head menunjuk node pertama."""

    CATEGORIES = {
        "keluarga": "Keluarga",
        "teman": "Teman",
        "kerja": "Kerja",
        "lainnya": "Lainnya",
    }
    PHONE_PATTERN = re.compile(r"[0-9]{8,15}")
    # Validasi format dasar; tidak membuktikan alamat email benar-benar aktif.
    EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")

    def __init__(self) -> None:
        self.head: Optional[ContactNode] = None

    @classmethod
    def validate_phone(cls, phone: str) -> str:
        phone = phone.strip()
        if cls.PHONE_PATTERN.fullmatch(phone) is None:
            raise ValueError("Nomor telepon harus terdiri dari 8-15 angka (0-9).")
        return phone

    @classmethod
    def validate_contact(
        cls,
        name: str,
        phone: str,
        email: str,
        category: str,
        custom_category: Optional[str] = None,
    ) -> tuple[str, str, str, str]:
        """Validasi empat atribut kontak dan pilihan kategori kustom.

        Nama kategori kustom hanya diterima setelah pengguna memilih 'Lainnya'.
        """
        name = name.strip()
        phone = cls.validate_phone(phone)
        email = email.strip()
        category = category.strip().casefold()

        if not name:
            raise ValueError("Nama kontak tidak boleh kosong.")
        if cls.EMAIL_PATTERN.fullmatch(email) is None:
            raise ValueError("Format email tidak valid.")
        if category not in cls.CATEGORIES:
            raise ValueError(
                "Kategori harus Keluarga, Teman, Kerja, atau Lainnya. "
                "Untuk membuat kategori sendiri, pilih Lainnya."
            )

        if category == "lainnya":
            custom_name = (custom_category or "").strip()
            if not custom_name:
                raise ValueError("Nama kategori lainnya tidak boleh kosong.")
            if len(custom_name) > 40:
                raise ValueError("Nama kategori lainnya maksimal 40 karakter.")
            if any(ord(char) < 32 or ord(char) == 127 for char in custom_name):
                raise ValueError("Nama kategori lainnya mengandung karakter tidak valid.")
            normalized_category = custom_name
        else:
            normalized_category = cls.CATEGORIES[category]

        return name, phone, email, normalized_category

    def find_by_phone(self, phone: str) -> Optional[ContactNode]:
        """Pencarian linear O(n) dengan nomor telepon sebagai kunci unik."""
        current = self.head
        while current is not None:
            if current.phone == phone:
                return current
            current = current.next
        return None

    def add_contact(
        self,
        name: str,
        phone: str,
        email: str,
        category: str,
        custom_category: Optional[str] = None,
    ) -> None:
        """Menambahkan node di head setelah validasi dan cek duplikasi."""
        name, phone, email, category = self.validate_contact(
            name, phone, email, category, custom_category
        )
        if self.find_by_phone(phone) is not None:
            raise ValueError("Nomor telepon tersebut sudah terdaftar.")

        new_node = ContactNode(name, phone, email, category)
        new_node.next = self.head
        self.head = new_node

    def delete_contact(self, phone: str) -> bool:
        """Menghapus node berdasarkan nomor; True jika ditemukan."""
        phone = self.validate_phone(phone)
        previous: Optional[ContactNode] = None
        current = self.head

        while current is not None:
            if current.phone == phone:
                if previous is None:  # Menghapus head
                    self.head = current.next
                else:  # Menghapus node tengah/akhir
                    previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

    def update_contact(
        self,
        old_phone: str,
        name: str,
        new_phone: str,
        email: str,
        category: str,
        custom_category: Optional[str] = None,
    ) -> bool:
        """Mengubah isi satu node tanpa mengubah referensi next."""
        old_phone = self.validate_phone(old_phone)
        current = self.find_by_phone(old_phone)
        if current is None:
            return False

        name, new_phone, email, category = self.validate_contact(
            name, new_phone, email, category, custom_category
        )
        # Optimasi Pertemuan 15: nomor tidak berubah -> tidak perlu scanning ulang.
        # Jika nomor berbeda, tetap lakukan pencarian untuk menjaga keunikan.
        if new_phone != old_phone:
            other = self.find_by_phone(new_phone)
            if other is not None and other is not current:
                raise ValueError("Nomor telepon baru sudah digunakan kontak lain.")

        current.name = name
        current.phone = new_phone
        current.email = email
        current.category = category
        return True

    def search_contact(self, mode: str, keyword: str) -> Iterator[ContactNode]:
        """Menghasilkan semua kontak yang cocok; tetap menelusuri linked list."""
        mode = mode.strip().casefold()
        keyword = keyword.strip()
        if mode not in ("nama", "name", "nomor", "phone"):
            raise ValueError("Mode pencarian harus nama atau nomor.")
        if not keyword:
            raise ValueError("Kata kunci pencarian tidak boleh kosong/spasi saja.")

        search_by_name = mode in ("nama", "name")
        current = self.head
        while current is not None:
            if search_by_name:
                matched = current.name.casefold() == keyword.casefold()
            else:
                matched = current.phone == keyword
            if matched:
                yield current
            current = current.next

    def iter_contacts(self) -> Iterator[ContactNode]:
        """Menelusuri seluruh kontak dari head sampai None."""
        current = self.head
        while current is not None:
            yield current
            current = current.next


def print_contact(contact: ContactNode) -> None:
    print(f"Nama     : {contact.name}")
    print(f"Telepon  : {contact.phone}")
    print(f"Email    : {contact.email}")
    print(f"Kategori : {contact.category}")
    print("-" * 37)


def ask_contact_data() -> tuple[str, str, str, str, Optional[str]]:
    """Minta data kontak; jika Lainnya dipilih, minta label kategori baru."""
    print("Masukkan data kontak:")
    name = input("Nama      : ")
    phone = input("No telepon: ")
    email = input("Email     : ")
    category = input("Kategori [Keluarga/Teman/Kerja/Lainnya]: ")
    custom_category = None
    if category.strip().casefold() == "lainnya":
        custom_category = input("Nama kategori lainnya (contoh: Owner/Dosen): ")
    return name, phone, email, category, custom_category


def run_menu() -> None:
    contacts = ContactLinkedList()
    while True:
        print("\n=== SISTEM MANAJEMEN KONTAK ===")
        print("1. Tambah kontak")
        print("2. Hapus kontak")
        print("3. Ubah kontak")
        print("4. Cari kontak")
        print("5. Tampilkan semua kontak")
        print("6. Keluar")
        choice = input("Pilih menu (1-6): ").strip()

        try:
            if choice == "1":
                contacts.add_contact(*ask_contact_data())
                print("Kontak berhasil ditambahkan.")
            elif choice == "2":
                phone = input("Masukkan nomor yang akan dihapus: ")
                if contacts.delete_contact(phone):
                    print("Kontak berhasil dihapus.")
                else:
                    print("Kontak tidak ditemukan.")
            elif choice == "3":
                # Verifikasi target SEBELUM meminta data baru (sesuai algoritma).
                old_phone = contacts.validate_phone(
                    input("Masukkan nomor kontak yang akan diubah: ")
                )
                if contacts.find_by_phone(old_phone) is None:
                    print("Kontak tidak ditemukan.")
                    continue
                print("Masukkan seluruh data pengganti (nomor boleh tetap sama).")
                data = ask_contact_data()
                contacts.update_contact(old_phone, *data)
                print("Kontak berhasil diperbarui.")
            elif choice == "4":
                mode = input("Cari berdasarkan [nama/nomor]: ")
                keyword = input("Kata kunci: ")
                found = False
                for contact in contacts.search_contact(mode, keyword):
                    print_contact(contact)
                    found = True
                if not found:
                    print("Kontak tidak ditemukan.")
            elif choice == "5":
                found = False
                for contact in contacts.iter_contacts():
                    print_contact(contact)
                    found = True
                if not found:
                    print("Daftar kontak masih kosong.")
            elif choice == "6":
                print("Program selesai. Terima kasih!")
                return
            else:
                print("Pilihan menu tidak valid. Masukkan angka 1-6.")
        except ValueError as error:
            print(f"Input ditolak: {error}")


if __name__ == "__main__":
    try:
        run_menu()
    except (EOFError, KeyboardInterrupt):
        # Diperbaiki dari temuan code review: input terputus tidak menampilkan traceback.
        print("\nInput terputus. Program dihentikan dengan aman.")
