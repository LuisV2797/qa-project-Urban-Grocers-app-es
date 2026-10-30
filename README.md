Sprint 8 - Luis Gabriel Viracachá 



---

En este sprint realizaremos pruebas a la aplicación Urban Groceres a través de Pycharm, ejecutando específicamente pruebas para la creación de un Kit.


## Pruebas

*Prueba 1: El número permitido de caracteres (1)*

- Se realiza la prueba colocando únicamente un caracter (l)
- Después de realizar está prueba se espera un resultado 201
- Al completarla, podemos observar que se arroja un resultado 201
- Por lo que la prueba ha **pasado** con éxito arrojando un código 201


*Prueba 2: El número permitido de caracteres (511)*

- Se realiza la prueba colocando el límite de caracteres permitido en el espacio (511 caracteres)
- Se espera un resultado 201 para esta prueba
- Al terminar la prueba, se obersva que ha **pasado** con éxito, arrojando un código 201

*Prueba 3: El número de caracteres es menor que la cantidad permitida (0)*

- Se realiza la prueba sin colocar ningún caracter en el espacio 
- Se espera un resultado 400 para esta prueba
- Al terminar la prueba, se obersva que ha **fallado**, arrojando un código 201

*Prueba 4: El número de caracteres es mayor que la cantidad permitida (512)*

- Se realiza la prueba colocando más del límite de caracteres permitido en el espacio (512)
- Se espera un resultado 400 para esta prueba
- Al terminar la prueba, se obersva que ha **fallado**, arrojando un código 201

*Prueba 5: Se permiten caracteres especiales (//++**)

- Se realiza la prueba colocando caracteres especiales en el espacio (//++**)
- Se espera un resultado 201 para esta prueba
- Al terminar la prueba, se obersva que ha **pasado** con éxito, arrojando un código 201

*Prueba 6: Se permiten espacios (L uis)*

- Se realiza la prueba colocando un espacio en medio de los caracteres (L uis)
- Se espera un resultado 201 para esta prueba
- Al terminar la prueba, se obersva que ha **pasado** con éxito, arrojando un código 201

*Prueba 7: Se permiten números (1234)*

- Se realiza la prueba colocando números en el espacio (1234)
- Se espera un resultado 201 para esta prueba
- Al terminar la prueba, se observa que ha **pasado** con éxito, arrojando un código 201

*Prueba 8: El parámetro no se pasa en la solicitud*

- Se realiza la prueba eliminando el párametro en la solicitud ()
- Se espera un resultado 400 para esta prueba
- Al terminar la prueba, se obersva que ha **fallado**, arrojando un código 500 por un error en el servidor interno.

*Prueba 9: Se ha pasado un tipo de parámetro diferente(Número)*

- Se realiza la prueba cambiando el parametro "Name" de un String previo (Luis)
a un número (123)
- Se espera un resultado 400 para esta prueba
Al realizar la prueba se obtiene un código 201 por lo que la prueba ha **fallado**