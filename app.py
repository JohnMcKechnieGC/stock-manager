import sqlite3

import streamlit as st

from database import (
    initialize_database,
    add_equipment,
    get_equipment,
)

from stock_service import (
    validate_equipment_name,
    get_stock_status,
    count_low_stock,
)

st.title("Equipment Stock Manager")

try:
    initialize_database()

    with st.form("equipment_form"):
        name = st.text_input("Equipment name")

        quantity = st.number_input(
            "Quantity",
            min_value=0,
            step=1
        )

        submitted = st.form_submit_button("Add equipment")

    if submitted:
        if not validate_equipment_name(name):
            st.error("Enter an equipment name.")
        else:
            add_equipment(name.strip(), quantity)
            st.success("Equipment added.")

    equipment = get_equipment()

    st.subheader("Current stock")

    for name, quantity in equipment:
        st.write(
            name,
            quantity,
            get_stock_status(quantity)
        )

    st.metric(
        "Low-stock items",
        count_low_stock(equipment)
    )

except sqlite3.Error:
    st.error("A database operation failed.")
