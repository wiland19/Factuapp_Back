from flask import Blueprint, request, jsonify
from src.models.facturas import Facturas


facturas_bp = Blueprint('facturas', __name__)

@facturas_bp.route('/', methods=['GET'])
def get_facturas():
    facturas = Facturas.get()
    return jsonify([factura.to_dict() for factura in facturas]), 200

@facturas_bp.route('/<int:id>', methods=['GET'])
def get_factura(id):
    factura = Facturas.get_by_id(id)

    if factura:
        return jsonify(factura.to_dict()), 200

    return jsonify({
        'message': 'Factura no encontrada'
    }), 404
    
@facturas_bp.route('/', methods=['POST'])
def create_factura():
    data = request.get_json()

    # Validación de texto
    if not isinstance(data['numero'], str) or data['numero'].strip() == '':
        return jsonify({
            'message': 'El número de factura debe ser texto válido'
        }), 400

    # Validaciones numéricas
    try:
        cliente_id = int(data['cliente_id'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El cliente debe ser un número válido'
        }), 400

    try:
        vendedor_id = int(data['vendedor_id'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El vendedor debe ser un número válido'
        }), 400

    try:
        total = float(data['total'])
    except (ValueError, TypeError):
        return jsonify({
            'message': 'El total debe ser un número válido'
        }), 400

    # Validaciones adicionales
    if cliente_id <= 0:
        return jsonify({
            'message': 'El cliente debe ser válido'
        }), 400

    if vendedor_id <= 0:
        return jsonify({
            'message': 'El vendedor debe ser válido'
        }), 400

    if total <= 0:
        return jsonify({
            'message': 'El total debe ser mayor a 0'
        }), 400

    factura = Facturas(
        numero=data['numero'],
        cliente_id=cliente_id,
        vendedor_id=vendedor_id,
        total=total
    )

    factura.save()

    return jsonify({
        'message': 'Factura creada exitosamente',
        'factura': factura.to_dict()
    }), 201

@facturas_bp.route('/<int:id>', methods=['PUT'])
def update_factura(id):
    data = request.get_json()

    factura = Facturas.get_by_id(id)

    if not factura:
        return jsonify({'message': 'Factura no encontrada'}), 404

    # Validación de texto (si viene)
    if 'numero' in data:
        if not isinstance(data['numero'], str) or data['numero'].strip() == '':
            return jsonify({'message': 'El número de factura debe ser texto válido'}), 400
        factura.numero = data['numero']

    # Validaciones numéricas opcionales
    if 'cliente_id' in data:
        try:
            cliente_id = int(data['cliente_id'])
            if cliente_id <= 0:
                return jsonify({'message': 'Cliente inválido'}), 400
            factura.cliente_id = cliente_id
        except (ValueError, TypeError):
            return jsonify({'message': 'Cliente debe ser número válido'}), 400

    if 'vendedor_id' in data:
        try:
            vendedor_id = int(data['vendedor_id'])
            if vendedor_id <= 0:
                return jsonify({'message': 'Vendedor inválido'}), 400
            factura.vendedor_id = vendedor_id
        except (ValueError, TypeError):
            return jsonify({'message': 'Vendedor debe ser número válido'}), 400

    if 'total' in data:
        try:
            total = float(data['total'])
            if total <= 0:
                return jsonify({'message': 'El total debe ser mayor a 0'}), 400
            factura.total = total
        except (ValueError, TypeError):
            return jsonify({'message': 'Total debe ser número válido'}), 400

    factura.save()

    return jsonify({
        'message': 'Factura actualizada exitosamente',
        'factura': factura.to_dict()
    }), 200

    