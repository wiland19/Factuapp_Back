from src.models.categorias import Categorias
from flask import Blueprint, request, jsonify

categorias_bp = Blueprint('categorias', __name__)

@categorias_bp.route('/', methods=['GET'])

def get_categorias():
    categorias = Categorias.get()
    categorias_list = []
    for categoria in categorias:
        categorias_list.append({
            'id': categoria.id,
            'nombre': categoria.nombre
        })
    return jsonify(categorias_list), 200

@categorias_bp.route('/<int:id>', methods=['GET'])
def get_categoria(id):
    categoria = Categorias.get_by_id(id)
    if categoria:
        categoria_data = {
            'id': categoria.id,
            'nombre': categoria.nombre
        }
        return jsonify(categoria_data), 200
    else:
        return jsonify({'message': 'Categoría no encontrada'}), 404

@categorias_bp.route('/', methods=['POST'])
def create_categoria():
    data = request.get_json()

    # Validaciones de texto
    if not isinstance(data['nombre'], str) or data['nombre'].strip() == '':
        return jsonify({
            'message': 'El nombre debe ser texto válido'
        }), 400

    if not isinstance(data['descripcion'], str) or data['descripcion'].strip() == '':
        return jsonify({
            'message': 'La descripción debe ser texto válido'
        }), 400

    # Validaciones adicionales
    if len(data['nombre'].strip()) < 5:
        return jsonify({
            'message': 'El nombre debe tener al menos 5 caracteres'
        }), 400

    if len(data['descripcion'].strip()) < 5:
        return jsonify({
            'message': 'La descripción debe tener al menos 5 caracteres'
        }), 400

    # Creación del objeto
    categoria = Categorias(
        nombre=data['nombre'].strip(),
        descripcion=data['descripcion'].strip()
    )

    categoria.save()

    return jsonify({
        'message': 'Categoría creada exitosamente',
        'categoria': categoria.to_dict()
    }), 201
    
    
@categorias_bp.route('/<int:id>', methods=['DELETE'])
def delete_categoria(id):
    categoria = Categorias.get_by_id(id)

    if categoria:
        categoria.delete()
        return jsonify({
            'message': 'Categoría eliminada exitosamente'
        }), 200
    else:
        return jsonify({
            'message': 'Categoría no encontrada'
        }), 404
    
@categorias_bp.route('/<int:id>', methods=['PUT'])
def update_categoria(id):
    categoria = Categorias.get_by_id(id)

    if not categoria:
        return jsonify({
            'message': 'Categoría no encontrada'
        }), 404

    data = request.get_json()

    # Validaciones de texto
    if not isinstance(data['nombre'], str) or data['nombre'].strip() == '':
        return jsonify({
            'message': 'El nombre debe ser texto válido'
        }), 400

    if not isinstance(data['descripcion'], str) or data['descripcion'].strip() == '':
        return jsonify({
            'message': 'La descripción debe ser texto válido'
        }), 400

    # Validaciones adicionales
    if len(data['nombre'].strip()) < 3:
        return jsonify({
            'message': 'El nombre debe tener al menos 3 caracteres'
        }), 400

    if len(data['descripcion'].strip()) < 5:
        return jsonify({
            'message': 'La descripción debe tener al menos 5 caracteres'
        }), 400

    # Actualizar datos
    categoria.nombre = data['nombre'].strip()
    categoria.descripcion = data['descripcion'].strip()

    categoria.save()

    return jsonify({
        'message': 'Categoría actualizada exitosamente',
        'categoria': categoria.to_dict()
    }), 200
    
