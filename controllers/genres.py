from flask import Blueprint, request, jsonify
from data.genres import GenresRepository

#router de generos
genres_router = Blueprint("genres",__name__)

#repositorio
repo = GenresRepository()

#metodos REST
@genres_router.get("/")
def get_genres():
    #obtener parametro
    limit = request.args.get("limit",5)
    
    #si existe, es un string
    if isinstance(limit,str):
        limit = int(limit)
    
    #obtener generos
    return repo.get_genres(limit)

@genres_router.get("/games/<string:name>")
def get_gender_games(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #obtener generos
    return repo.gender_games(name)

@genres_router.get("/<string:name>")
def gender_exists(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar genero
    res = repo.gender_exists(name)
    
    #mensaje de exito
    return jsonify({"msg":"gender exists" if res else "gender doesn't exists"}), 200

@genres_router.post("/")
def create_gender():    
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #crear registro
    repo.create_gender(**data)
    
    #mensaje de exito
    return jsonify({"msg":"gender created!!"}), 200

@genres_router.post("/asign")
def asign_game():
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #crear registro
    res = repo.asign_game(**data)
    
    #validar respuesta
    if not res:
        return jsonify({"detail":"game or gender doesn't exist"}), 404
    
    #mensaje de exito
    return jsonify({"msg":"asignment done!!"}), 200

@genres_router.delete("/quit/<string:name>")
def quit_gender(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar genero
    repo.quit_gender(name)
    
    #mensaje de exito
    return jsonify({"msg":"gender deleted!!"}), 200

@genres_router.delete("/<string:name>")
def delete_gender(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar genero
    repo.delete_gender(name)
    
    #mensaje de exito
    return jsonify({"msg":"gender deleted!!"}), 200