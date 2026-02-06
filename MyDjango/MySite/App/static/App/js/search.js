document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('searchInput');
    const autocompleteResults = document.getElementById('autocompleteResults');
    if (!searchInput || !autocompleteResults) return;
    
    let timeoutId;

    searchInput.addEventListener('input', function() {
        clearTimeout(timeoutId);
        const query = this.value.trim();
        
        if (query.length < 2) {
            autocompleteResults.classList.remove('active');
            return;
        }
        
        timeoutId = setTimeout(() => fetchAutocompleteResults(query), 300);
    });

    function fetchAutocompleteResults(query) {
        autocompleteResults.innerHTML = '<div class="loading">Поиск...</div>';
        autocompleteResults.classList.add('active');
        
        fetch(`/search-autocomplete/?q=${encodeURIComponent(query)}`)
            .then(response => response.json())
            .then(displayAutocompleteResults)
            .catch(error => {
                console.error('Ошибка:', error);
                autocompleteResults.innerHTML = '<div class="no-results">Ошибка загрузки</div>';
                autocompleteResults.classList.add('active');
            });
    }

    function displayAutocompleteResults(results) {
        if (!results || results.length === 0) {
            autocompleteResults.innerHTML = '<div class="no-results">Ничего не найдено</div>';
            autocompleteResults.classList.add('active');
            return;
        }

        let html = '';
        results.forEach(item => {
            html += `
                <div class="autocomplete-item" data-slug="${item.slug}">
                    <div class="autocomplete-name">${item.name}</div>
                    <div class="autocomplete-details">
                        <span class="autocomplete-category">${item.category__name}</span>
                        <span class="autocomplete-type">${item.software_type}</span>
                    </div>
                </div>
            `;
        });

        autocompleteResults.innerHTML = html;
        autocompleteResults.classList.add('active');

        document.querySelectorAll('.autocomplete-item').forEach(item => {
            item.addEventListener('click', function() {
                const slug = this.getAttribute('data-slug');
                window.location.href = `/product/${slug}/`;
            });
        });
    }

    document.addEventListener('click', function(event) {
        if (!searchInput.contains(event.target) && !autocompleteResults.contains(event.target)) {
            autocompleteResults.classList.remove('active');
        }
    });

    searchInput.addEventListener('keypress', function(event) {
        if (event.key === 'Enter' && this.value.trim()) {
            autocompleteResults.classList.remove('active');
        }
    });
});