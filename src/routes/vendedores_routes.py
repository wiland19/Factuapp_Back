from flask import Blueprint, request, jsonify
from src.models.vendedores import Vendedores

vendedores_bp = Blueprint('vendedores', __name__)

#Metodo Get en Vendedores

@vendedores_bp.route('/', methods=['GET'])
def get_vendedores():
    vendedores = Vendedores.get()
    return jsonify([vendedor.to_dict() for vendedor in vendedores]), 200

@vendedores_bp.route('/<int:id>', methods=['GET'])
def get_vendedor(id):
    vendedor = Vendedores.get_by_id(id)

    if not vendedor:
        return jsonify({
            'message': 'Vendedor no encontrado'
        }), 404

    return jsonify(vendedor.to_dict()), 200

@vendedores_bp.route('/', methods=['POST'])
def create_vendedor():
    data = request.get_json()

    # Validaciones de texto
    if not isinstance(data['codigo'], str) or data['codigo'].strip() == '':
        return jsonify({
            'message': 'El código debe ser texto válido'
        }), 400

    if not isinstance(data['nombre'], str) or data['nombre'].strip() == '':
        return jsonify({
            'message': 'El nombre debe ser texto válido'
        }), 400

    if not isinstance(data['email'], str) or data['email'].strip() == '':
        return jsonify({
            'message': 'El email debe ser texto válido'
        }), 400

    if not isinstance(data['estado'], str) or data['estado'].strip() == '':
        return jsonify({
            'message': 'El estado debe ser texto válido'
        }), 400

    # Validaciones numéricas
    try:
        documento = int(data['documento'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El documento debe ser un número válido'
        }), 400

    try:
        telefono = int(data['telefono'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El teléfono debe ser un número válido'
        }), 400

    # Validaciones adicionales
    if documento <= 0:
        return jsonify({
            'message': 'El documento debe ser mayor a 0'
        }), 400

    if telefono <= 0:
        return jsonify({
            'message': 'El teléfono debe ser mayor a 0'
        }), 400

    if len(str(telefono)) != 10:
        return jsonify({
            'message': 'El teléfono debe tener exactamente 10 dígitos'
        }), 400

    if '@' not in data['email'] or '.' not in data['email']:
        return jsonify({
            'message': 'El email no es válido'
        }), 400

    vendedor = Vendedores(
        codigo=data['codigo'],
        nombre=data['nombre'],
        documento=str(documento),
        telefono=str(telefono),
        email=data['email'],
        estado=data['estado']
    )

    vendedor.save()

    return jsonify({
        'message': 'Vendedor creado exitosamente',
        'vendedor': vendedor.to_dict()
    }), 201
    
# Metodo DELETE
@vendedores_bp.route('/<int:id>', methods=['DELETE'])
def delete_vendedor(id):
    vendedor = Vendedores.get_by_id(id)

    if vendedor:
        vendedor.delete()
        return jsonify({
            'message': 'Vendedor eliminado exitosamente'
        }), 200
    else:
        return jsonify({
            'message': 'Vendedor no encontrado'
        }), 404



@vendedores_bp.route('/<int:id>', methods=['PUT'])
def update_vendedor(id):
    vendedor = Vendedores.get_by_id(id)

    if not vendedor:
        return jsonify({
            'message': 'Vendedor no encontrado'
        }), 404

    data = request.get_json()

    # Validaciones de texto
    if not isinstance(data['codigo'], str) or data['codigo'].strip() == '':
        return jsonify({
            'message': 'El código debe ser texto válido'
        }), 400

    if not isinstance(data['nombre'], str) or data['nombre'].strip() == '':
        return jsonify({
            'message': 'El nombre debe ser texto válido'
        }), 400

    if not isinstance(data['email'], str) or data['email'].strip() == '':
        return jsonify({
            'message': 'El email debe ser texto válido'
        }), 400

    if not isinstance(data['estado'], str) or data['estado'].strip() == '':
        return jsonify({
            'message': 'El estado debe ser texto válido'
        }), 400

    # Validaciones numéricas
    try:
        documento = int(data['documento'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El documento debe ser un número válido'
        }), 400

    try:
        telefono = int(data['telefono'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El teléfono debe ser un número válido'
        }), 400

    # Validaciones adicionales
    if documento <= 0:
        return jsonify({
            'message': 'El documento debe ser mayor a 0'
        }), 400

    if telefono <= 0:
        return jsonify({
            'message': 'El teléfono debe ser mayor a 0'
        }), 400

    if len(str(telefono)) != 10:
        return jsonify({
            'message': 'El teléfono debe tener exactamente 10 dígitos'
        }), 400

    if '@' not in data['email'] or '.' not in data['email']:
        return jsonify({
            'message': 'El email no es válido'
        }), 400

    # Actualizar datos
    vendedor.codigo = data['codigo']
    vendedor.nombre = data['nombre']
    vendedor.documento = str(documento)
    vendedor.telefono = str(telefono)
    vendedor.email = data['email']
    vendedor.estado = data['estado']

    vendedor.save()

    return jsonify({
        'message': 'Vendedor actualizado exitosamente',
        'vendedor': vendedor.to_dict()
    }), 200

