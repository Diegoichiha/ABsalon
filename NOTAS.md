# AB Salon Equipment — rediseño sobre Furnexa (local, sin publicar)
- Preview: puerto 5320 (launch.json `absalon-equipment`). Regenerar: `python build.py`.
- Estructura Furnexa recreada en HTML/CSS/JS: hero slider, marquee, categorías carrusel, historia, banner 3 columnas, grid, contadores, guías, CTA, newsletter, footer. Cesta -> "Quote list" (modelo MAP, sin precios).
- Datos reales (copia Wayback 2026-08-17 de absalonequipment.com): categorías, 65 líneas de producto, teléfonos, dirección, horario, desde 1982. Fotos de tarjetas de categoría = reales (250px).
- PLACEHOLDERS: fotos hero/banner/productos son stock de Unsplash (reemplazar por fotos del cliente); sin precios ni SKUs reales; formulario sin backend; email del cliente desconocido; marcas (Collins, Gamma & Bross, Takara Belmont) tomadas del sitio actual; cifras 44+/70+/9 derivadas de datos reales.
- Pendiente: tipografías Clash Display/Satoshi vía Fontshare (licencia), página FAQ/shipping/returns, versión móvil afinada, logo (usa monograma AB; el original está en assets/img/logo.png).

## v2 (referente Furnexa afinado)
- Animaciones: título del hero por letras, hot-spot pulsante con línea, headings por palabra, texto "scrub" con iconos en círculo, parallax en fotos, contadores, galería en marquee con caja CTA central, slider oscuro con anillos, botones con relleno deslizante y efecto magnético.
- Best sellers en contenedor con líneas finas y tarjetas grises limpias; set de iconos de línea (silla, espejo, tijeras, secador, lavacabezas, camión, regla, llave, tag).
- Blog: blog.html + 6 artículos (blog-*.html). Marcados "Draft": el de sillas hidráulicas parafrasea el sitio del cliente; los demás son borradores redactados por mí a partir de los servicios del cliente, deben validarse.
