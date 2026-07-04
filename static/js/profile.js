document.addEventListener('DOMContentLoaded', function () {
    const input = document.getElementById('id_profile_picture');
    const preview = document.getElementById('profile-image-preview');

    if (!input || !preview) {
        return;
    }

    input.addEventListener('change', function () {
        const file = this.files && this.files[0];

        if (!file) {
            return;
        }

        const reader = new FileReader();
        reader.onload = function (event) {
            preview.src = event.target.result;
        };
        reader.readAsDataURL(file);
    });
});
