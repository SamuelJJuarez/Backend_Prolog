from flask import Blueprint, request, jsonify
from data.games import GamesRepository

#router de juegos
games_router = Blueprint("games",__name__)

#repositorio
repo = GamesRepository()

#metodos REST
@games_router.get("/")
def get_games():
    #obtener parametro
    limit = request.args.get("limit",5)
    
    #si existe, es un string
    if isinstance(limit,str):
        limit = int(limit)
    
    #obtener juegos
    return repo.get_games(limit)

@games_router.get("/grade")
def get_games_superior_grade():
    #obtener parametro
    grade = request.args.get("val",50)
    
    #si existe, es un string
    if isinstance(grade,str):
        grade = int(grade)
    
    #obtener juegos
    return jsonify(repo.superior_grade(grade)), 200

@games_router.get("/summer")
def activate_summer_sale():
    #activar modo
    res = repo.summer_sale()
    
    #validar respuesta
    if not res:
        return jsonify({"detail":"summer mode wasn't activated"}), 422
    
    #activar el modo de oferta
    return jsonify({"msg":"summer mode activated, don't vist this route again"}), 200

@games_router.get("/<string:name>")
def game_exists(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar juego
    res = repo.game_exists(name)
    
    #mensaje de exito
    return jsonify({"msg":"game exists" if res else "game doesn't exists"}), 200

@games_router.post("/")
def create_game():    
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #crear registro
    repo.create_game(**data)
    
    #mensaje de exito
    return jsonify({"msg":"game created!!"}), 200

@games_router.post("/suggest")
def quality_price_game():    
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #ejecutar consulta
    res = repo.quality_price(**data)
    
    #retornar sugerencias
    return jsonify(res), 200

@games_router.delete("/<string:name>")
def delete_game(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar juego
    repo.delete_game(name)
    
    #mensaje de exito
    return jsonify({"msg":"game deleted!!"}), 200

@games_router.put("/<string:name>/status")
def change_game_status(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
        
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
        
    #obtener datos
    data = request.get_json()
    status = data.get("status")
    
    if not status:
        return jsonify({"detail":"status is required"}), 422
        
    #ejecutar cambio de estado
    res = repo.change_game_status(name, status)
    
    #validar respuesta
    if not res:
        return jsonify({"detail":"could not change status"}), 400
        
    return jsonify({"msg":f"game status changed to {status}!!"}), 200

@games_router.get("/<string:name>/recommend")
def recommend_games(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
        
    #ejecutar recomendación
    recommendations = repo.recommend_by_genre(name)
    
    return jsonify(recommendations), 200
    
    