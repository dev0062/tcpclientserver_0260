import socket # library penghubung antar alamat address

HOST = '127.0.0.1'
PORT = 65437

# Gunakan socket.SOCK_STREAM (tambah garis bawah)
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
        # 1. COBA JADI CLIENT DULU
        s.connect((HOST, PORT))
        print("=== MASUK SEBAGAI CLIENT ===")
        print("Tersambung ke teman! (Ketik 'exit' untuk berhenti)")

        while True:
            pesan = input("\n[KAMU]: ")
            s.sendall(pesan.encode())
            
            if pesan.lower() == 'exit':
                print("\n[INFO] Kamu menutup obrolan.")
                break

            # Menerima balasan dari server (tambah tanda =)
            data = s.recv(1024)
            
            if not data or data.decode().lower() == 'exit':
                print("\n[INFO] Teman telah menutup obrolan.")
                break

            # Gunakan kurung kurawal {} untuk f-string
            print(f"[TEMAN]: {data.decode()}")

    except ConnectionRefusedError:
        # 2. KALAU GAGAL KONEK (karena belum ada server), OTOMATIS JADI SERVER
        print("=== MASUK SEBAGAI SERVER ===")
        s.bind((HOST, PORT))
        s.listen()
        print(f"Menunggu teman chat di {HOST}:{PORT}...")

        # Tambah tanda '=' untuk assignment
        conn, addr = s.accept()
        with conn:
            print(f"Teman terhubung dari {addr}!")
            
            while True:
                # Tambah tanda '=' untuk assignment
                data = conn.recv(1024)
                
                if not data or data.decode().lower() == 'exit':
                    print("\n[INFO] Teman telah keluar.")
                    break
                
                # Gunakan kurung kurawal {} untuk f-string
                print(f"\n[TEMAN]: {data.decode()}")
                
                balasan = input("[KAMU]: ")
                conn.sendall(balasan.encode())

                if balasan.lower() == 'exit':
                    print("\n[INFO] Kamu menutup obrolan.")
                    break