%predicados dinamicos
:-dynamic juego/4. %nombre, fecha de salida, puntuacion y estado
:-dynamic estudio/1. %quien desarrolla
:-dynamic plataforma/1. %plataforma del juego
:-dynamic genero/1. %genero de juegos
:-dynamic desarrolla/2. %recibe juego y estudio
:-dynamic disponible/3. %recibe juego, plataforma y precio
:-dynamic pertenece/2. %recibe juego y genero

:-discontiguous juego/4, estudio/1, plataforma/1, genero/1, desarrolla/2, disponible/3, pertenece/2.


%reglas dinamicas
:- assertz((esJuego(J) :- juego(J,_,_,activo))).
:- assertz((esEstudio(E) :- estudio(E))).
:- assertz((esPlataforma(P) :- plataforma(P))).
:- assertz((esGenero(G) :- genero(G))).

%archivo de hechos dinamico (se configura desde python)
:-dynamic facts_file/1.

%predicados a persistir
predicado_persistente(juego/4).
predicado_persistente(estudio/1).
predicado_persistente(plataforma/1).
predicado_persistente(genero/1).
predicado_persistente(desarrolla/2).
predicado_persistente(disponible/3).
predicado_persistente(pertenece/2).

%escribir contenido del archivo
escribirContenido(Hecho) :- facts_file(F),
                        open(F,append,Stream),
                        writeq(Stream,Hecho),
                        write(Stream,'.'),nl(Stream),
                        close(Stream).

%reescribir el archivo
reescribirContenido :- facts_file(F),
                        open(F, write, Stream),
                        write(Stream,''),
                        forall(
                            predicado_persistente(Nombre/Aridad),
                            (functor(Patron,Nombre,Aridad),
                                forall(
                                    call(Patron),
                                    (writeq(Stream, Patron),
                                        write(Stream,'.'),
                                        nl(Stream)
                                    )
                                )
                            )
                        ),
                        close(Stream).

%registrar hecho
registrarHecho(Hecho) :- functor(Hecho,Nombre,Aridad),
                            predicado_persistente(Nombre/Aridad),
                            assertz(Hecho),
                            escribirContenido(Hecho).

eliminarHecho(Hecho) :- functor(Hecho,Nombre,Aridad),
                            predicado_persistente(Nombre/Aridad),
                            retract(Hecho),
                            reescribirContenido.

%reglas fijas
esDesarrollado(E,J) :- juego(J,_,_,activo),
                        estudio(E),
                        desarrolla(E,J).

estaDisponible(P,J,PR) :- juego(J,_,_,activo),
                        plataforma(P),
                        disponible(P,J,PR).

perteneceGenero(G,J) :- juego(J,_,_,activo),
                        genero(G),
                        pertenece(G,J).

/*
    Regresa juegos que superen la calificacion dada
*/
calificacionSuperior(C,J,Cal) :- juego(J,_,Cal,activo),
                            Cal >= C.

/*
    recomienda juegos que superen la calificacion dada
    y que no pasen del precio dado
*/
calidadPrecio(C,P,J,Cal,PL,PR) :- juego(J,_F,Cal,activo),
                            plataforma(PL),
                            disponible(PL,J,PR),
                            PR =< P,
                            Cal >= C.
/*
    obtiene las calificaciones de cada juego
    del estudio solicitado y las devuelve a
    python para calcular un promedio
*/
estudioCalificacion(E,C,J) :- estudio(E),
                            desarrolla(E,J),
                            juego(J,_,C,activo).

/*
    toda la tienda al 90% de descuento
*/
ofertaVerano :-
    findall(disponible(P,J,PR), disponible(P,J,PR), Lista),
    aplicarDescuento(Lista).

aplicarDescuento([]).
aplicarDescuento([disponible(P,J,PR)|Resto]) :-
    NPR is PR * 0.10,
    retract(disponible(P,J,PR)),
    assertz(disponible(P,J,NPR)),
    aplicarDescuento(Resto).

/*
    Cierra el estudio solicitado eliminando sus juegos
    y todo lo relacionado
*/
bancarrotaEstudio(E) :-
    estudio(E),
    forall(
        desarrolla(E,J),
        (
            retractall(juego(J,_,_,_)),
            retractall(desarrolla(E,J)),
            retractall(disponible(_,J,_)),
            retractall(pertenece(_,J))
        )
    ),
    retractall(estudio(E)),
    reescribirContenido.


/*
    Retira una plataforma junto con sus disponibilidades
*/
retiraPlataforma(P) :- plataforma(P),
                        findall(disponible(P,J,PR), disponible(P,J,PR), Lista),
                        eliminaDisponibles(Lista),
                        retract(plataforma(P)),
                        reescribirContenido.

eliminaDisponibles([]).
eliminaDisponibles([disponible(P,J,PR)|Resto]) :- retract(disponible(P,J,PR)),
                                                  eliminaDisponibles(Resto).


/*
    quita un genero y sus asignaciones de juegos
*/
quitaGenero(G) :- genero(G),
                    findall(pertenece(G,J), pertenece(G,J), Lista),
                    eliminaPertenencia(Lista),
                    retract(genero(G)),
                    reescribirContenido.

eliminaPertenencia([]).
eliminaPertenencia([pertenece(G,J)|Resto]) :- retract(pertenece(G,J)),
                                              eliminaPertenencia(Resto).

/*
    Cambia el estado de un juego
*/
cambiarEstadoJuego(J, Estado) :-
    retract(juego(J, F, C, _)),
    assertz(juego(J, F, C, Estado)),
    reescribirContenido.

/*
    Recomienda juegos del mismo género
*/
recomendar_por_genero(J, Recomendado) :-
    juego(J, _, _, activo),
    perteneceGenero(G, J),
    perteneceGenero(G, Recomendado),
    Recomendado \= J.

