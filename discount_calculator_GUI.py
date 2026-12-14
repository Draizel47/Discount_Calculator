import ipywidgets as widgets
from IPython.display import display, clear_output


def calculate_totals(
    price: float, discount_rate: float, quantity: int
) -> tuple[float, float, float]:
    subtotal = price * quantity
    discount_amount = subtotal * (discount_rate / 100)
    final_total = subtotal - discount_amount
    return subtotal, discount_amount, final_total


# 2. KOMPONEN ANTARMUKA (UI WIDGETS)
title_label = widgets.HTML("<h3>🧮 Aplikasi Discount Calculator</h3>")

price_input = widgets.Text(
    description="Harga (Rp):",
    placeholder="Contoh: 50000",
    style={"description_width": "110px"},
)
discount_input = widgets.Text(
    description="Diskon (%):",
    placeholder="0 - 100 (contoh: 15)",
    style={"description_width": "110px"},
)
quantity_input = widgets.Text(
    description="Jumlah:",
    placeholder="Bilangan bulat (contoh: 2)",
    style={"description_width": "110px"},
)

calculate_btn = widgets.Button(
    description="Hitung Total",
    button_style="primary",
    icon="calculator",
)
reset_btn = widgets.Button(
    description="Reset",
    button_style="warning",
)

output_area = widgets.Output()


# 3. FUNGSI VALIDASI & EVENT HANDLER TOMBOL
def on_calculate_clicked(b):
    with output_area:
        clear_output()
        raw_price = price_input.value.strip()
        raw_discount = discount_input.value.strip()
        raw_qty = quantity_input.value.strip()

        # Validasi kosong
        if not raw_price or not raw_discount or not raw_qty:
            print("❌ Error: Semua kolom input wajib diisi.")
            return

        # Validasi harga
        try:
            price = float(raw_price)
            if not (price > 0) or price == float("inf"):
                print("❌ Error: Harga harus berupa angka positif lebih dari 0.")
                return
        except ValueError:
            print("❌ Error: Harga harus berupa angka yang valid.")
            return

        # Validasi diskon
        try:
            discount_rate = float(raw_discount)
            if not (0 <= discount_rate <= 100):
                print("❌ Error: Diskon harus berada di antara 0 hingga 100%.")
                return
        except ValueError:
            print("❌ Error: Diskon harus berupa angka yang valid.")
            return

        # Validasi kuantitas
        try:
            quantity = int(raw_qty)
            if quantity <= 0:
                print("❌ Error: Jumlah barang minimal 1.")
                return
        except ValueError:
            print("❌ Error: Jumlah barang harus berupa bilangan bulat positif.")
            return

        # Proses hitung menggunakan fungsi inti yang sama
        subtotal, discount_amount, final_total = calculate_totals(
            price, discount_rate, quantity
        )

        # Tampilkan hasil terformat
        print("=" * 40)
        print("          RINCIAN PEMBAYARAN")
        print("=" * 40)
        print(f"Harga Satuan   : Rp {price:,.2f}")
        print(f"Jumlah Barang  : {quantity}")
        print(f"Subtotal       : Rp {subtotal:,.2f}")
        print(f"Diskon ({discount_rate:g}%)   : -Rp {discount_amount:,.2f}")
        print("-" * 40)
        print(f"Total Akhir    : Rp {final_total:,.2f}")
        print("=" * 40)


def on_reset_clicked(b):
    price_input.value = ""
    discount_input.value = ""
    quantity_input.value = ""
    with output_area:
        clear_output()


# Hubungkan tombol dengan fungsinya
calculate_btn.on_click(on_calculate_clicked)
reset_btn.on_click(on_reset_clicked)

# Susun tata letak aplikasi dan tampilkan
button_box = widgets.HBox([calculate_btn, reset_btn])
app_layout = widgets.VBox(
    [title_label, price_input, discount_input, quantity_input, button_box, output_area]
)
display(app_layout)
