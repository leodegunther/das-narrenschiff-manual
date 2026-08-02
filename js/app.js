document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll('.modulo-toggle').forEach(function (toggle) {
        toggle.addEventListener('click', function (e) {
            e.preventDefault();
            toggle.closest('li').classList.toggle('abierto');
        });
    });

    // --- El reposicionamiento del índice al módulo/enlace activo ahora
    // corre en un <script> en línea, justo después del <aside>, generado
    // por generador.py — corre más temprano (durante el parseo del HTML,
    // antes del primer pintado) que si esperara a este archivo externo,
    // evitando el salto visible que causaba hacerlo acá. Ver render_pagina_modulo()
    // en generador.py.

    // --- Buscador: busca en título Y contenido de todas las páginas -------
    const form = document.querySelector('.busqueda');
    const input = document.querySelector('.busqueda input');

    if (!form || !input || typeof SEARCH_INDEX === 'undefined') return;

    const profundidad = (typeof window.PROFUNDIDAD_SITIO === 'string') ? window.PROFUNDIDAD_SITIO : '';

    const normalizar = (texto) => texto
        .toLowerCase()
        .normalize('NFD')
        .replace(/[\u0300-\u036f]/g, '');

    // --- Construir el cuadro desplegable de resultados ---------------------
    const desplegable = document.createElement('div');
    desplegable.className = 'busqueda-resultados';
    desplegable.style.display = 'none';
    form.style.position = 'relative';
    form.appendChild(desplegable);

    function fragmentoConContexto(texto, consultaNormalizada) {
        const textoNorm = normalizar(texto);
        const i = textoNorm.indexOf(consultaNormalizada);
        if (i === -1) return texto.slice(0, 90) + (texto.length > 90 ? '…' : '');
        const inicio = Math.max(0, i - 40);
        const fin = Math.min(texto.length, i + consultaNormalizada.length + 40);
        return (inicio > 0 ? '…' : '') + texto.slice(inicio, fin) + (fin < texto.length ? '…' : '');
    }

    function ocultarResultados() {
        desplegable.style.display = 'none';
        desplegable.innerHTML = '';
    }

    function mostrarResultados(coincidencias, consultaNormalizada) {
        desplegable.innerHTML = '';
        if (coincidencias.length === 0) {
            const vacio = document.createElement('p');
            vacio.className = 'busqueda-resultados__vacio';
            vacio.textContent = 'Sin resultados.';
            desplegable.appendChild(vacio);
        } else {
            coincidencias.slice(0, 12).forEach(function (item) {
                const a = document.createElement('a');
                a.href = profundidad + item.url;
                a.className = 'busqueda-resultados__item';

                const titulo = document.createElement('span');
                titulo.className = 'busqueda-resultados__titulo';
                titulo.textContent = item.titulo;
                a.appendChild(titulo);

                if (item.texto) {
                    const fragmento = document.createElement('span');
                    fragmento.className = 'busqueda-resultados__fragmento';
                    fragmento.textContent = fragmentoConContexto(item.texto, consultaNormalizada);
                    a.appendChild(fragmento);
                }

                desplegable.appendChild(a);
            });
        }
        desplegable.style.display = 'block';
    }

    function buscar(consulta) {
        const consultaNormalizada = normalizar(consulta.trim());
        if (consultaNormalizada === '') {
            ocultarResultados();
            return null;
        }
        return SEARCH_INDEX.filter(function (item) {
            return normalizar(item.titulo).includes(consultaNormalizada)
                || normalizar(item.texto).includes(consultaNormalizada);
        });
    }

    input.addEventListener('input', function () {
        const coincidencias = buscar(input.value);
        if (coincidencias === null) return;
        mostrarResultados(coincidencias, normalizar(input.value.trim()));
    });

    form.addEventListener('submit', function (e) {
        e.preventDefault();
        const coincidencias = buscar(input.value);
        if (!coincidencias || coincidencias.length === 0) return;
        if (coincidencias.length === 1) {
            window.location.href = profundidad + coincidencias[0].url;
        }
        // Si hay varias, el desplegable ya está visible — no navega solo.
    });

    document.addEventListener('click', function (e) {
        if (!form.contains(e.target)) {
            ocultarResultados();
        }
    });

    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') ocultarResultados();
    });
});
