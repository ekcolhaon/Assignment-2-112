const button = document.getElementById('hello-button');

if (button) {
    button.addEventListener('click', function () {
        document.getElementById('message').textContent = 'Thanks for visiting my page!';
    });
}
