from flask import Blueprint, request, jsonify
from data.platforms import PlatformsRepository

#router de plataformas
platforms_router = Blueprint("platforms",__name__)

#repositorio
repo = PlatformsRepository()

#metodos REST
@platforms_router.get("/")
def get_platforms():
    #obtener parametro
    limit = request.args.get("limit",5)
    
    #si existe, es un string
    if isinstance(limit,str):
        limit = int(limit)
    
    #obtener plataformas
    return repo.get_platforms(limit)

@platforms_router.get("/games/<string:name>")
def get_platform_games(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #obtener plataformas
    return repo.platform_games(name)

@platforms_router.get("/<string:name>")
def platform_exists(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar plataforma
    res = repo.platform_exists(name)
    
    #mensaje de exito
    return jsonify({"msg":"platform exists" if res else "platform doesn't exists"}), 200

@platforms_router.post("/")
def create_platform():    
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #crear registro
    repo.create_platform(**data)
    
    #mensaje de exito
    return jsonify({"msg":"platform created!!"}), 200

@platforms_router.post("/asign")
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
        return jsonify({"detail":"game or platform doesn't exist"}), 404
    
    #mensaje de exito
    return jsonify({"msg":"asignment done!!"}), 200

@platforms_router.delete("/retire/<string:name>")
def retire_platform(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar plataforma
    repo.retire_platform(name)
    
    #mensaje de exito
    return jsonify({"msg":"platform deleted!!"}), 200

@platforms_router.delete("/<string:name>")
def delete_platform(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar plataforma
    repo.delete_platform(name)
    
    #mensaje de exito
    return jsonify({"msg":"platform deleted!!"}), 200