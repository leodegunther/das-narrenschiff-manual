    document.addEventListener("DOMContentLoaded", function () {
        document.querySelectorAll('.modulo-toggle').forEach(function (toggle) {
            toggle.addEventListener('click', function (e) {
                e.preventDefault();
                toggle.closest('li').classList.toggle('abierto');
            });
        });

        // --- Buscador: filtra módulos y subítems del índice ---------------
        const form = document.querySelector('.busqueda');
        const input = document.querySelector('.busqueda input');
        const modulos = Array.from(document.querySelectorAll('aside > ul > li'));

        if (form) {
            form.addEventListener('submit', function (e) { e.preventDefault(); });
        }

        if (input) {
            input.addEventListener('input', function () {
                const consulta = input.value.trim().toLowerCase();

                modulos.forEach(function (li) {
                    const texto = li.textContent.trim().toLowerCase();
                    const coincide = consulta === '' || texto.includes(consulta);
                    li.style.display = coincide ? '' : 'none';

                    if (consulta === '') {
                        li.classList.toggle('abierto', li.dataset.defecto === 'abierto');
                    } else if (coincide) {
                        li.classList.add('abierto');
                    }
                });
            });
        }
    });
