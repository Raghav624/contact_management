
// # #Ask for confirmation before deleting a contact.
document.addEventListener("DOMContentLoaded", function () {
    const deleteForm = document.querySelector(".delete-form");

    if (deleteForm) {
        deleteForm.addEventListener("submit", function (event) {
            if (!confirm("Are you sure you want to delete this contact?")) {
                event.preventDefault();
            }
        });
    }
});
