document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('nav a');
    const currentLocation = window.location.pathname;

    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentLocation) {
            link.classList.add('active');
        }
    });

    const toggleMobileNav = () => {
        const nav = document.querySelector('nav');
        nav.classList.toggle('mobile-nav');
    };

    document.querySelector('.nav-toggle').addEventListener('click', toggleMobileNav);

    const smoothScroll = (target) => {
        document.querySelector(target).scrollIntoView({
            behavior: 'smooth'
        });
    };

    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            smoothScroll(this.getAttribute('href'));
        });
    });

    // Placeholder for loading dynamic content
    const loadContent = async (url) => {
        try {
            const response = await fetch(url);
            const data = await response.json();
            console.log(data);
        } catch (error) {
            console.error('Error loading content:', error);
        }
    };

    // Example usage
    // loadContent('/api/transactions?user_id=1');
});