document.addEventListener('DOMContentLoaded', function() {
    AOS.init({
        duration: 1000,
        easing: 'ease-out',
        once: true,
        offset: 100,
        mirror: false,
        anchorPlacement: 'top-bottom'
    });

    const heroSwiper = new Swiper('.hero-swiper', {
        loop: true,
        autoplay: {
            delay: 5000,
            disableOnInteraction: false,
        },
        pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
        effect: 'fade',
        fadeEffect: {
            crossFade: true
        }
    });

    const quickLinksSwiper = new Swiper('.quick-links-swiper', {
        slidesPerView: 2,
        spaceBetween: 20,
        breakpoints: {
            640: {
                slidesPerView: 3,
            },
            768: {
                slidesPerView: 4,
            },
            1024: {
                slidesPerView: 6,
            }
        }
    });

    const partnersSwiper = new Swiper('.partners-swiper', {
        slidesPerView: 2,
        spaceBetween: 20,
        loop: true,
        autoplay: {
            delay: 3000,
            disableOnInteraction: false,
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
        breakpoints: {
            640: {
                slidesPerView: 3,
            },
            768: {
                slidesPerView: 4,
            },
            1024: {
                slidesPerView: 5,
            }
        }
    });

    const mapStatsSwiper = new Swiper('.map-stats-swiper', {
        slidesPerView: 2,
        spaceBetween: 20,
        loop: true,
        autoplay: {
            delay: 3000,
            disableOnInteraction: false,
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
        breakpoints: {
            640: {
                slidesPerView: 3,
            },
            768: {
                slidesPerView: 4,
            },
            1024: {
                slidesPerView: 5,
            }
        }
    });

    const pressTabs = document.querySelectorAll('.press-tab');
    const pressPanels = document.querySelectorAll('.press-panel');

    pressTabs.forEach(tab => {
        tab.addEventListener('click', function() {
            const targetTab = this.dataset.tab;

            pressTabs.forEach(t => t.classList.remove('active'));
            pressPanels.forEach(p => p.classList.remove('active'));

            this.classList.add('active');
            document.getElementById(`${targetTab}-panel`).classList.add('active');
        });
    });

    const navbarToggle = document.getElementById('navbarToggle');
    const navbarMenu = document.getElementById('navbarMenu');

    if (navbarToggle && navbarMenu) {
        navbarToggle.addEventListener('click', function() {
            navbarMenu.classList.toggle('active');
            this.classList.toggle('active');
        });

        const dropdownItems = document.querySelectorAll('.navbar-item.dropdown');
        dropdownItems.forEach(item => {
            const link = item.querySelector('.navbar-link');
            link.addEventListener('click', function(e) {
                if (window.innerWidth <= 768) {
                    e.preventDefault();
                    // Close other dropdowns
                    dropdownItems.forEach(otherItem => {
                        if (otherItem !== item) {
                            otherItem.classList.remove('active');
                        }
                    });
                    item.classList.toggle('active');
                }
            });
        });
        
        // Close dropdowns when clicking outside on mobile
        document.addEventListener('click', function(e) {
            if (window.innerWidth <= 768) {
                if (!e.target.closest('.navbar-item.dropdown')) {
                    dropdownItems.forEach(item => {
                        item.classList.remove('active');
                    });
                }
            }
        });
    }


    const scrollTopBtn = document.getElementById('scrollTop');
    if (scrollTopBtn) {
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                scrollTopBtn.classList.add('visible');
            } else {
                scrollTopBtn.classList.remove('visible');
            }
        });

        scrollTopBtn.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }

    if (typeof stations !== 'undefined' && document.getElementById('uzbekistanMap')) {
        initUzbekistanMap();
    }
});

function initUzbekistanMap() {
    const map = L.map('uzbekistanMap').setView([41.3, 64.5], 6);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);

    const iesIcon = L.divIcon({
        className: 'station-marker ies-marker',
        html: '<div class="marker-content"><i class="fas fa-industry"></i></div>',
        iconSize: [40, 40],
        iconAnchor: [20, 40],
        popupAnchor: [0, -40]
    });

    const iemIcon = L.divIcon({
        className: 'station-marker iem-marker',
        html: '<div class="marker-content"><i class="fas fa-building"></i></div>',
        iconSize: [40, 40],
        iconAnchor: [20, 40],
        popupAnchor: [0, -40]
    });

    stations.forEach(station => {
        const icon = station.type === 'ies' ? iesIcon : iemIcon;
        const marker = L.marker([station.lat, station.lng], { icon: icon }).addTo(map);

        const popupContent = `
            <div class="station-popup">
                <h4>${station.name}</h4>
                <p>${station.description}</p>
                <p><strong>Quvvat:</strong> ${station.capacity}</p>
                <a href="/stations/${station.id}/" class="popup-link">Batafsil</a>
            </div>
        `;
        marker.bindPopup(popupContent);

        marker.on('click', function() {
            loadStationModal(station.id);
        });
    });
}

function loadStationModal(stationId) {
    fetch(`/stations/modal/${stationId}/`)
        .then(response => response.text())
        .then(html => {
            console.log('Station modal loaded');
        })
        .catch(error => console.error('Error loading station modal:', error));
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

