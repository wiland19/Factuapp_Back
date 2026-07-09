from flask import Blueprint, request, jsonify
from src.models.detalle_factura import DetalleFactura


detalle_factura_bp = Blueprint('detalle_factura', __name__)

@detalle_factura_bp.route('/', methods=['GET'])
def get_detalles():
    detalles = DetalleFactura.get()
    return jsonify([detalle.to_dict() for detalle in detalles]), 200

@detalle_factura_bp.route('/<int:id>', methods=['GET'])
def get_detalle(id):
    detalle = DetalleFactura.get_by_id(id)

    if not detalle:
        return jsonify({
            'message': 'Detalle de factura no encontrado'
        }), 404

    return jsonify(detalle.to_dict()), 200

@detalle_factura_bp.route('/', methods=['POST'])
def create_detalle_factura():
    data = request.get_json()

    # Validaciones numéricas
    try:
        factura_id = int(data['factura_id'])
    except (ValueError, TypeError):
        return jsonify({'message': 'La factura debe ser un número válido'}), 400

    try:
        producto_id = int(data['producto_id'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El producto debe ser un número válido'}), 400

    try:
        cantidad = int(data['cantidad'])
    except (ValueError, TypeError):
        return jsonify({'message': 'La cantidad debe ser un número entero'}), 400

    try:
        precio_unitario = float(data['precio_unitario'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El precio unitario debe ser un número válido'}), 400

    # Validaciones adicionales
    if factura_id <= 0:
        return jsonify({'message': 'La factura debe ser válida'}), 400

    if producto_id <= 0:
        return jsonify({'message': 'El producto debe ser válido'}), 400

    if cantidad <= 0:
        return jsonify({'message': 'La cantidad debe ser mayor a 0'}), 400

    if precio_unitario <= 0:
        return jsonify({'message': 'El precio unitario debe ser mayor a 0'}), 400

    # Crear objeto
    detalle = DetalleFactura(
        factura_id=factura_id,
        producto_id=producto_id,
        cantidad=cantidad,
        precio_unitario=precio_unitario
    )

    detalle.save()

    return jsonify({
        'message': 'Detalle de factura creado exitosamente',
        'detalle': detalle.to_dict()
    }), 201
    
    
@detalle_factura_bp.route('/<int:id>', methods=['DELETE'])
def delete_detalle(id):
    detalle = DetalleFactura.get_by_id(id)

    if not detalle:
        return jsonify({
            'message': 'Detalle de factura no encontrado'
        }), 404

    detalle.delete()

    return jsonify({
        'message': 'Detalle de factura eliminado correctamente'
    }), 200
    
@detalle_factura_bp.route('/<int:id>', methods=['PUT'])
def update_detalle_factura(id):

    data = request.get_json()

    # Buscar el registro
    detalle = DetalleFactura.get_by_id(id)
    if not detalle:
        return jsonify({'message': 'Detalle de factura no encontrado'}), 404

    # Validaciones numéricas
    try:
        factura_id = int(data['factura_id'])
    except (ValueError, TypeError):
        return jsonify({'message': 'La factura debe ser un número válido'}), 400

    try:
        producto_id = int(data['producto_id'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El producto debe ser un número válido'}), 400

    try:
        cantidad = int(data['cantidad'])
    except (ValueError, TypeError):
        return jsonify({'message': 'La cantidad debe ser un número entero'}), 400

    try:
        precio_unitario = float(data['precio_unitario'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El precio unitario debe ser un número válido'}), 400

    # Validaciones adicionales
    if factura_id <= 0:
        return jsonify({'message': 'La factura debe ser válida'}), 400

    if producto_id <= 0:
        return jsonify({'message': 'El producto debe ser válido'}), 400

    if cantidad <= 0:
        return jsonify({'message': 'La cantidad debe ser mayor a 0'}), 400

    if precio_unitario <= 0:
        return jsonify({'message': 'El precio unitario debe ser mayor a 0'}), 400

    # Actualizar datos
    detalle.factura_id = factura_id
    detalle.producto_id = producto_id
    detalle.cantidad = cantidad
    detalle.precio_unitario = precio_unitario

    detalle.save()  # o update() según tu modelo

    return jsonify({
        'message': 'Detalle de factura actualizado exitosamente',
        'detalle': detalle.to_dict()
    }), 200
