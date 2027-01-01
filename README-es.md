# nxnative Easy

**[Descargar para Mac](https://github.com/nalancer08/nxnative-easy/releases/latest/download/nxnative-Easy-macOS-arm64.zip)** · [English](README.md) · **Español** · [Web](https://nalancer08.github.io/nxnative-easy/es/)

Organiza tus juegos de Switch en una biblioteca de Mac. Desde la ficha de cada juego puedes jugar, instalarlo en tu iPhone o iPad y ver de dónde viene tu última partida.

![Biblioteca de Easy en Mac con Metroid Dread seleccionado, el botón Jugar, una partida de iPhone y los dispositivos](docs/readme/library-es.webp)

[Ampliar captura](docs/readme/library-es.webp) · [Pruebas de Metroid Dread](dm/games/010093801237C000/README.md)

*La biblioteca, los dispositivos y las partidas muestran datos de ejemplo.*

## Instala Easy en tu Mac

1. Abre el ZIP, arrastra **nxnative Easy.app** a **Aplicaciones** y ábrela desde ahí.
2. Para preparar juegos necesitas un Mac con Apple silicon y macOS 26.6 o posterior. [Instala Xcode 27.2](https://developer.apple.com/news/releases/?id=10292026a) y ábrelo una vez.
3. Si vas a jugar en iPhone o iPad, instala el componente de iOS en **Xcode → Configuración → Componentes**.

Si macOS te pide autorizar esta descarga, intenta abrir la app primero y ve a **Configuración del Sistema → Privacidad y seguridad → Abrir de todos modos**. [Instrucciones de Apple](https://support.apple.com/es-mx/102445)

## Compatibilidad

<!-- BEGIN GENERATED COMPATIBILITY LINKS -->
[Nintendo Switch 1 · 695](https://nalancer08.github.io/nxnative-easy/es/?console=switch1#games) · [Nintendo Switch 2 · 95](https://nalancer08.github.io/nxnative-easy/es/?console=switch2#games) · [Tabla completa de juegos probados](dm/games/README.md#games)
<!-- END GENERATED COMPATIBILITY LINKS -->

Filtra el catálogo por consola y busca por título o versión. Cada ficha indica qué versiones y dispositivos se probaron y sus limitaciones. Los juegos de Switch 2 se preparan en Mac desde un NUP o una carpeta extraída. [Formatos y requisitos de Switch 2](docs/switch2.md)

## Añade tu primer juego

Pulsa **Añadir juego**, elige **Mac** o **iPhone / iPad** y selecciona tus archivos. Easy no incluye juegos ni llaves. Para los paquetes cifrados de Switch 1 necesitas tu propio archivo `prod.keys`.

Antes de compilar, revisa qué actualización se aplicará. En este ejemplo Easy detectó el juego base 1.0.0 y seleccionó la actualización 2.1.0.

<img src="docs/readme/update-es.webp" width="462" alt="Easy identifica Metroid Dread y marca la actualización 2.1.0 para preparar el juego.">

Elige dónde guardar el resultado y pulsa **Preparar juego**.

- **En Mac**, abre tu biblioteca y pulsa **Jugar**.
- **En iPhone o iPad**, conecta el dispositivo por USB, desbloquéalo y pulsa **Confiar** si te lo pide. Sigue los pasos de Easy para firmar e instalar con tu cuenta Apple.

Necesitas un iPhone con A17 Pro o posterior, o un iPad con M1 o posterior, con iOS o iPadOS 26 o superior. [Cómo instalar y renovar la firma](docs/game-maintenance.md)

## Actualiza varios juegos

Pulsa el icono de lista junto a **Motor**. En **Actualizar juegos**, marca las versiones de Mac y de iPhone/iPad que quieras y pulsa **Preparar selección**. Easy comprueba los gráficos guardados y prepara una versión a la vez. Para instalar en el iPhone o iPad, abre el juego en tu biblioteca.

Si solo va a caducar la firma, pulsa **Renovar firma** en el juego. También puedes [comprimir los gráficos guardados](docs/game-options-and-cleanup.md#compress-cached-graphics) para liberar espacio.

## Continúa tu partida en otro dispositivo

Usa la misma versión del juego y el mismo contenido adicional en ambos dispositivos. En el menú del juego en iPhone o iPad, pulsa **Activar sincronización** y selecciona la carpeta que usa Easy en tu Mac. Por defecto es **iCloud Drive → nxnative Easy → Saves**.

![Menú de inicio en iPhone con el usuario local Alex y la opción Vincular jugador](docs/readme/iphone-es.webp)

Guarda la partida y cierra el juego. En el otro dispositivo, espera a que termine la comprobación antes de jugar. El **Usuario 1** conserva su historial. Para otro usuario, prepara el juego con Easy 1.40 o posterior en ambos dispositivos. Pulsa **Vincular jugador** y elige el mismo número de jugador de iCloud en ambos. Cada jugador conserva su propio historial. Si las dos copias cambiaron, Easy conserva ambas y te deja elegir. [Configuración y respaldos](docs/icloud-saves.md)

## Prueba tu control en Mac

Abre **Configuración → Control**. Mueve los sticks y aprieta los gatillos para ver la respuesta antes de abrir el juego. En iPhone y iPad también puedes [ajustar los botones táctiles](docs/personal-ios.md#touch-editor).

<img src="docs/readme/controller-es.webp" width="560" alt="Prueba de control con los botones A y RB activos, las posiciones de los sticks y la presión de los gatillos.">

## Créditos y recursos

[seedds/nxnative](https://github.com/seedds/nxnative) aporta el motor y los perfiles de juegos. Easy añade la biblioteca, la preparación guiada y la instalación en tus dispositivos. [Opciones de juego y almacenamiento](docs/game-options-and-cleanup.md) · [Créditos originales](README-original.md#acknowledgements) · [Licencia MIT](LICENSE)

[App portable y actualizaciones](docs/portable-desktop.md) · [Instalación desde código y comandos](README-comandos.md) · [Desarrollo](docs/development.md)
