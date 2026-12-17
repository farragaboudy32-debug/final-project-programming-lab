from datetime import date, time
import streamlit as st
from src.Services.hospital_services import hospital_service


def login_page(service):
    st.title("🏥 Hospital System")
    with st.form("login"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.form_submit_button("Log in"):
            user = service.login(email, password)
            if user:
                st.session_state.user = user      # remember who logged in
                st.rerun()                        # restart the page, now logged in
            else:
                st.error("Wrong email or password")
    st.caption("Demo accounts (password 123): may@h.de (doctor), tom@h.de (nurse), "
               "lena@h.de (receptionist), bob@mail.de (patient)")

def pick_patient(service):
    patients = service.get_patients()
    if not patients:
        st.info("No patients yet.")
        return None
    return st.selectbox("Patient", patients, format_func=lambda p: f"#{p.id} {p.name}")

def show_list(items, empty_text):
    if not items:
        st.caption(empty_text)
    for item in items:
        st.write("- " + item.summary())

def register_page(service, user):
    with st.form("register", clear_on_submit=True):
        name = st.text_input("Full name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        birthday = st.date_input("Birthday", date(1990, 1, 1), min_value=date(1900, 1, 1))
        if st.form_submit_button("Register"):
            if name and email and password:
                p = service.register_patient(user, name, email, password, str(birthday))
                st.success(f"Registered {p.name} (ID #{p.id})")
            else:
                st.warning("Please fill in all fields")

def appointment_page(service, user):
    the_patient = pick_patient(service)
    the_doctor = st.selectbox("Doctor", service.get_doctors(), format_func=lambda d: d.name)
    day = st.date_input("Date", date.today())
    hour = st.time_input("Time", time(9, 0))
    reason = st.text_input("Reason")
    if st.button("Book appointment") and the_patient:
        service.book_appointment(user, the_patient, str(day), the_doctor,
                                 hour.strftime("%H:%M"), reason)
        st.success("Appointment booked")

def billing_page(service, user):
    the_patient = pick_patient(service)
    if the_patient is None:
        return
    with st.form("bill", clear_on_submit=True):
        description = st.text_input("Description", "Consultation")
        amount = st.number_input("Amount (€)", min_value=0.0, value=80.0)
        if st.form_submit_button("Create bill"):
            service.create_bill(user, the_patient, str(date.today()), description, amount)
            st.success("Bill created")

    st.subheader(f"Bills for {the_patient.name}")
    for b in service.get_bills(user, the_patient):
        col1, col2 = st.columns([4, 1])
        col1.write(b.summary())
        if not b.paid and col2.button("Mark paid", key=f"pay{b.id}"):
            service.pay_bill(user, b.id)
            st.rerun()

def records_page(service, user):
    the_patient = pick_patient(service)
    if the_patient is None:
        return
    if user.can("write_notes"):
        with st.form("note", clear_on_submit=True):
            text = st.text_area("Write a note")
            if st.form_submit_button("Save note") and text:
                service.add_note(user, the_patient, str(date.today()), text)
                st.success("Note saved")
    st.subheader("Appointments")
    show_list(service.get_appointments(user, the_patient), "No appointments")
    st.subheader("Notes")
    show_list(service.get_notes(user, the_patient), "No notes")

def my_records_page(service, user):
    st.subheader("My appointments")
    show_list(service.get_appointments(user, user), "No appointments")
    st.subheader("My notes")
    show_list(service.get_notes(user, user), "No notes")
    st.subheader("My bills")
    show_list(service.get_bills(user, user), "No bills")

def run():
    st.set_page_config(page_title="Hospital System", page_icon="🏥")

    # create the service once and remember it
    if "service" not in st.session_state:
        st.session_state.service = hospital_service(add_demo=True)
        st.session_state.user = None
    service = st.session_state.service
    user = st.session_state.user

    # not logged in → show the login page and stop
    if user is None:
        login_page(service)
        return

    # sidebar: who am I + log out
    st.sidebar.write(f"Logged in as **{user.name}** ({user.role})")
    if st.sidebar.button("Log out"):
        st.session_state.user = None
        st.rerun()

    # build the menu: page name → function that draws it
    pages = {}
    if user.can("register_patients"):
        pages["Register patient"] = register_page
    if user.can("book_appointments"):
        pages["Book appointment"] = appointment_page
    if user.can("manage_bills"):
        pages["Billing"] = billing_page

    if user.can("view_records"):
        pages["Patient records"] = records_page
    if user.can("view_own_records"):
        pages["My records"] = my_records_page

    choice = st.sidebar.radio("Menu", list(pages))
    st.title(choice)
    try:
        pages[choice](service, user)          # draw the chosen page
    except (PermissionError, ValueError) as error:
        st.error(str(error))                  # show errors nicely instead of crashing
