// Basic client-side validation for donor form
function validateDonorForm() {
    const name = document.getElementById("donor_name").value.trim();
    const age = parseInt(document.getElementById("donor_age").value, 10);
    const phone = document.getElementById("donor_phone").value.trim();
    const bloodGroup = document.getElementById("donor_blood_group").value;

    if (!name || !phone || !bloodGroup || !age) {
        alert("Please fill all required fields.");
        return false;
    }

    if (age < 18 || age > 65) {
        alert("Donor age must be between 18 and 65.");
        return false;
    }

    if (phone.length < 8) {
        alert("Please enter a valid phone number.");
        return false;
    }

    return true;
}

// Validation for blood request form
function validateRequestForm() {
    const patient = document.getElementById("patient_name").value.trim();
    const city = document.getElementById("request_city").value.trim();
    const phone = document.getElementById("request_phone").value.trim();
    const bg = document.getElementById("blood_group_needed").value;

    if (!patient || !city || !phone || !bg) {
        alert("Please fill all required fields.");
        return false;
    }

    if (phone.length < 8) {
        alert("Please enter a valid phone number.");
        return false;
    }

    return true;
}
