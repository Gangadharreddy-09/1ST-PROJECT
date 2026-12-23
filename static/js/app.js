
document.addEventListener("DOMContentLoaded", () => {
    const dateInput = document.querySelector(
        'input[name="appointment_date"]'
    );

    if (dateInput) {
        const today = new Date();
        const localDate = [
            today.getFullYear(),
            String(today.getMonth() + 1).padStart(2, "0"),
            String(today.getDate()).padStart(2, "0")
        ].join("-");

        dateInput.min = localDate;
    }
});
