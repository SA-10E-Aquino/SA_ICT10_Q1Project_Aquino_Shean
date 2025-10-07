from js import document
from pyodide.ffi import create_proxy

def calculate_order(event):
    event.preventDefault()

    items = document.querySelectorAll("input[type=checkbox][name=item]")
    total = 0
    order_list = []

    for item in items:
        if item.checked:
            name = item.value
            price = float(item.getAttribute("data-price"))

            qty_input = None
            try: 
                parent = item.closest(".menu-item")
                if parent:
                    qty_input = parent.querySelector('input[type="number"]')
            except Exception:
                    qty_input = None


            safe_name = (
                name.replace("","_")
                .replace("-","_")
                .replace(",","")
                .replace(".","")
                .replace("","")
            )

            if not qty_input:
                qty_input_name = f"qty{safe_name}"
                qty_input = document.querySelector(f'input[name="{qty_input_name}"]')

            qty = int(qty_input.value) if qty_input and qty_input.value else 1

            total += price * qty
            order_list.append(f"{name} x {qty} - ₱{price:.2f} each")

    summary_html = "<br>".join(order_list) if order_list else "No items selected."
    document.getElementById("orderSummary").innerHTML = summary_html
    document.getElementById("total").innerHTML = f"<b> {total:.2f}</b>"

def reset_order(event):
    event.preventDefault()
    document.getElementById("orderSummary").innerHTML = "No items selected"
    document.getElementById("total").innerHTML = "<b>Total: ₱0.00</b>"

    checkboxes = document.querySelectorAll("input[type=checkbox][name=item]")
    for box in checkboxes:
        box.checked = False

    qty_inputs = document.querySelectorAll("input[type=number]")
    for qty in qty_inputs:
        qty.value = ""


    name_field = document.getElementById("custName")
    contact_field = document.getElementById("custContact")
    address_field = document.getElementById("custAddress")
    if name_field:
        name_field.value = ""
    if contact_field:
        contact_field.value = ""
    if address_field:
        address_field.value = ""

form = document.getElementById("orderForm")
if form:
    form.addEventListener("submit", create_proxy(calculate_order))

reset_btn = document.getElementById("resetBtn")
if reset_btn:
    reset_btn.addEventListener("click", create_proxy(reset_order))