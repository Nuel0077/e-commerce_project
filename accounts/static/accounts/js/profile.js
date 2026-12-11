
// Get the profile picture input
const profilePictureInput = document.getElementById('id_profile_picture');

let previousImageURL = null;

if (profilePictureInput) {

    profilePictureInput.addEventListener('change', function () {

        const selectedFile = this.files[0];

        if (!selectedFile) {
            return;
        }

        // Validate the selected file
        if (!selectedFile.type.startsWith('image/')) {
            alert('Please select a valid image file.');
            this.value = '';
            return;
        }

        // Release the previous temporary image URL
        if (previousImageURL) {
            URL.revokeObjectURL(previousImageURL);
        }

        // Create a temporary URL for the new picture
        previousImageURL = URL.createObjectURL(selectedFile);

        // Update the navbar profile picture
        let navProfilePicture = document.getElementById('nav-profile-picture');
        const navProfilePlaceholder = document.getElementById('nav-profile-placeholder');

        if (navProfilePicture) {
            navProfilePicture.src = previousImageURL;
        } else if (navProfilePlaceholder) {
            const newNavPicture = document.createElement('img');

            newNavPicture.src = previousImageURL;
            newNavPicture.alt = 'Profile picture';
            newNavPicture.className = 'nav-profile-picture';
            newNavPicture.id = 'nav-profile-picture';

            navProfilePlaceholder.replaceWith(newNavPicture);
        }

        // Update the small upload preview
        const imagePreview = document.getElementById('profile-image-preview');
        const imagePlaceholder = document.getElementById('profile-image-placeholder');

        imagePreview.src = previousImageURL;
        imagePreview.hidden = false;

        if (imagePlaceholder) {
            imagePlaceholder.hidden = true;
        }

        // Update the main profile picture
        let mainProfilePicture = document.getElementById('profile-picture-display');

        if (mainProfilePicture) {

            mainProfilePicture.src = previousImageURL;

        } else {

            const mainProfilePlaceholder = document.getElementById('profile-picture-placeholder');

            const newProfilePicture = document.createElement('img');

            newProfilePicture.src = previousImageURL;
            newProfilePicture.alt = 'Profile picture';
            newProfilePicture.className = 'profile-picture';
            newProfilePicture.id = 'profile-picture-display';

            mainProfilePlaceholder.replaceWith(newProfilePicture);

        }

    });

}
