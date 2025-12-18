nama = input("Masukkan nama lengkap: ")
telepon = input("Masukkan nomor telepon: ")
email = input("Masukkan email: ")

valid = True

if not nama.replace(" ", "").isalpha():
    print("Error: Nama lengkap hanya boleh berisi huruf dan spasi.")
    valid = False

if not telepon.isdigit():
    print("Error: Nomor telepon hanya boleh berisi angka.")
    valid = False

if "@" not in email or "." not in email:
    print("Error: Format email tidak valid (harus mengandung '@' dan '.').")
    valid = False

if valid:
    print("Data pendaftaran valid.")