const API_URL = "http://127.0.0.1:8000"; // Usa la IP, no 'localhost'

async function init() {
    console.log("Iniciando conexión con la API en " + API_URL);
    try {
        const res = await fetch(`${API_URL}/brands`);
        if (!res.ok) throw new Error("Respuesta de API no es OK");
        const brands = await res.json();

        const select = document.getElementById('brandSelect');
        brands.forEach(b => {
            select.innerHTML += `<option value="${b.id}">${b.name}</option>`;
        });
        console.log("✅ Marcas cargadas correctamente");
    } catch (error) {
        console.error("❌ Error detallado:", error);
        alert("Error conectando con la API. Revisa la consola (F12)");
    }
}

init();
        // 1. Cargar Marcas al iniciar
        async function loadBrands() {
            const res = await fetch(`${API_URL}/brands`);
            const brands = await res.json();
            const select = document.getElementById('brandSelect');
            brands.forEach(b => {
                select.innerHTML += `<option value="${b.id}">${b.name}</option>`;
            });
        }

        // 2. Cargar Modelos cuando cambie la Marca
        // Evento cuando cambia la marca
document.getElementById('brandSelect').addEventListener('change', async (e) => {
    const brandId = e.target.value;
    const modelSelect = document.getElementById('modelSelect');

    // 1. Si no hay ID de marca (eligió la opción por defecto), limpiamos y salimos
    if (!brandId) {
        modelSelect.innerHTML = '<option value="">Selecciona una marca primero...</option>';
        modelSelect.disabled = true;
        return;
    }

    console.log("Cargando modelos para la marca ID:", brandId);
    modelSelect.innerHTML = '<option value="">Cargando...</option>';
    modelSelect.disabled = true;

    try {
        // 2. Construimos la URL con cuidado
        const res = await fetch(`${API_URL}/brands/${brandId}/models`);

        if (!res.ok) throw new Error("Error en la respuesta del servidor");

        const models = await res.json();

        // 3. Verificamos que 'models' sea realmente una lista
        if (Array.isArray(models)) {
            modelSelect.innerHTML = '<option value="">Selecciona un modelo...</option>';
            models.forEach(m => {
                modelSelect.innerHTML += `<option value="${m.id}">${m.name}</option>`;
            });
            modelSelect.disabled = false;
        }
    } catch (error) {
        console.error("❌ Fallo al cargar modelos:", error);
        alert("No se pudieron cargar los modelos de esta marca.");
    }
});

        // 3. Botón de Tasar
        document.getElementById('btnTasar').addEventListener('click', async () => {
            const modelId = document.getElementById('modelSelect').value;
            const year = document.getElementById('yearInput').value;
            const resultArea = document.getElementById('resultArea');

            if(!modelId || !year)  {
            alert("Pro favor, selecciona un modelo y el ano.");
            return;
            }
           // return alert("Completa los datos");

            try {
                console.log("Enviando peticion de tas...");
                const res = await fetch(`${API_URL}/estimate?model_id=${modelId}&year=${year}`);
                const data = await res.json();

                if(res.ok && data.status === "success") {
                    document.getElementById('avgPrice').innerText = `RD$ ${data.results.avg.toLocaleString('en-US', {minimumFractionDigits: 2})}`;
                    document.getElementById('minPrice').innerText = `${data.results.min.toLocaleString('en-US')}`;
                    document.getElementById('maxPrice').innerText = `${data.results.max.toLocaleString('en-US')}`;

                    //mostrar el area de resultados
                    resultArea.classList.remove('d-none');
                    console.log("✅ Resultados mostrados en pantalla");
                } else {
                     alert("No hay suficientes datos para este ano/modelo");
                       //alert(data.detail || "No hay datos suficientes");
                }
            } catch (error) {
                console.error("Error en el boton:", error)
                alert("Error al procesar los datos de la API");
            }
        });

        loadBrands();