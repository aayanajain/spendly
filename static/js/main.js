const demo = document.getElementById('demo-dialog');

if (demo) {
    const trigger = document.getElementById('show-demo');
    const player = demo.querySelector('.demo-player');
    const closeButton = demo.querySelector('button');

    trigger.addEventListener('click', () => {
        const video = document.createElement('iframe');
        video.title = 'Spendly demo video';
        video.tabIndex = 0;
        video.src = player.dataset.videoUrl;
        video.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        video.referrerPolicy = 'strict-origin-when-cross-origin';
        player.replaceChildren(video);
        demo.showModal();
    });

    closeButton.addEventListener('click', () => demo.close());
    demo.addEventListener('click', (event) => {
        if (event.target !== demo) return;
        const rect = demo.getBoundingClientRect();
        if (event.clientX < rect.left || event.clientX > rect.right ||
            event.clientY < rect.top || event.clientY > rect.bottom) {
            demo.close();
        }
    });

    // Native Escape dismissal and both click paths all fire close.
    demo.addEventListener('close', () => {
        if (demo.open) return;
        player.replaceChildren();
        trigger.focus({ preventScroll: true });
    });
}
