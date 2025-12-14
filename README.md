# Análisis Léxico de Logs SSH

Este proyecto implementa un analizador léxico (lexer) en Python utilizando la biblioteca SLY para procesar archivos de log del servicio SSH en sistemas Linux.

- Procesamiento de logs SSH estructurados
- Categorización de eventos de autenticación
- Estadísticas detalladas por fecha, hora, máquina, usuario e IP
- Clasificación de direcciones IP (clase A/B/C, pública/privada)

## 📝 Implementación

Utiliza 4 lexers secuenciales:

1. **LogLexer**: Procesa fecha, hora y máquina
2. **LogLexer2**: Identifica el tipo de evento
3. **LogLexer3**: Extrae el nombre de usuario
4. **LogLexer4**: Procesa direcciones IP y las clasifica
