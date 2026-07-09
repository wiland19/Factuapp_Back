from flask import Blueprint, request, jsonify
from src.models.productos import Productos


productos_bp = Blueprint('productos', __name__)

#Metodo GET-Todos los Productod
@productos_bp.route('/', methods=['GET'])
def get_productos():
    productos = Productos.get()
    return jsonify([producto.to_dict() for producto in productos]), 200

#Metodo GET-ID
@productos_bp.route('/<int:id>', methods=['GET'])
def get_producto(id):
    producto = Productos.get_by_id(id)

    if not producto:
        return jsonify({
            'message': 'Producto no encontrado'
        }), 404

    return jsonify(producto.to_dict()), 200


#Metodo POST
@productos_bp.route('/', methods=['POST'])
def create_producto():
    data = request.get_json()
    
#Primero realizamos las validaciones antes de crear el objeto

#Valicaiones campos vacios y campos numericos
    if not isinstance(data['codigo'], str) or data['codigo'].strip() == '':
        return jsonify({'message': 'El código debe ser texto válido'}), 400

    if not isinstance(data['nombre_producto'], str) or data['nombre_producto'].strip() == '':
        return jsonify({'message': 'El nombre del producto debe ser texto válido'}), 400

    if not isinstance(data['descripcion'], str) or data['descripcion'].strip() == '':
        return jsonify({'message': 'La descripción debe ser texto válido'}), 400

    if not isinstance(data['unidad_medida'], str) or data['unidad_medida'].strip() == '':
        return jsonify({'message': 'La unidad de medida debe ser texto válido'}), 400

    if not isinstance(data['estado'], str) or data['estado'].strip() == '':
        return jsonify({'message': 'El estado debe ser texto válido'}), 400

#Validaciones numericas en campo texto y campo nulo, lista o demas obejtos
    try:
        precio_compra = float(data['precio_compra'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El precio de compra debe ser un número válido'}), 400

    try:
        precio_venta = float(data['precio_venta'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El precio de venta debe ser un número válido'}), 400

    try:
        stock = int(data['stock'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El stock debe ser un número entero'}), 400

    try:
        id_categoria = int(data['id_categoria'])
    except (ValueError, TypeError):
        return jsonify({'message': 'La categoría debe ser un número válido'}), 400

   #Validaciones de campos negativos 
    if precio_compra <= 0:
        return jsonify({'message': 'El precio de compra debe ser mayor a 0'}), 400

    if precio_venta <= 0:
        return jsonify({'message': 'El precio de venta debe ser mayor a 0'}), 400

    if stock < 0:
        return jsonify({'message': 'El stock no puede ser negativo'}), 400

    if id_categoria <= 0:
        return jsonify({'message': 'La categoría debe ser válida'}), 400

    #Creacion del objeto despues de las validaciones
    producto = Productos(
        codigo=data['codigo'],
        nombre_producto=data['nombre_producto'],
        descripcion=data['descripcion'],
        precio_compra=precio_compra,
        precio_venta=precio_venta,
        unidad_medida=data['unidad_medida'],
        stock=stock,
        estado=data['estado'],
        id_categoria=id_categoria
    )

    producto.save()
    return jsonify({
        'message': 'Producto creado exitosamente',
        'producto': producto.to_dict()
    }), 201
    
#Metodo DELETE
@productos_bp.route('/<int:id>', methods=['DELETE'])
def delete_producto(id):
    producto = Productos.get_by_id(id)
    if producto:
        producto.delete()
        return jsonify({'message': 'Producto eliminado exitosamente'}), 200
    else:
        return jsonify({'message': 'Producto no encontrado'}), 404
    
# Metodo PUT
@productos_bp.route('/<int:id>', methods=['PUT'])
def update_producto(id):
    producto = Productos.get_by_id(id)

    if not producto:
        return jsonify({'message': 'Producto no encontrado'}), 404

    data = request.get_json()

    # Validaciones de texto
    if not isinstance(data['codigo'], str) or data['codigo'].strip() == '':
        return jsonify({'message': 'El código debe ser texto válido'}), 400

    if not isinstance(data['nombre_producto'], str) or data['nombre_producto'].strip() == '':
        return jsonify({'message': 'El nombre del producto debe ser texto válido'}), 400

    if not isinstance(data['descripcion'], str) or data['descripcion'].strip() == '':
        return jsonify({'message': 'La descripción debe ser texto válido'}), 400

    if not isinstance(data['unidad_medida'], str) or data['unidad_medida'].strip() == '':
        return jsonify({'message': 'La unidad de medida debe ser texto válido'}), 400

    if not isinstance(data['estado'], str) or data['estado'].strip() == '':
        return jsonify({'message': 'El estado debe ser texto válido'}), 400

    # Validaciones numéricas
    try:
        precio_compra = float(data['precio_compra'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El precio de compra debe ser un número válido'}), 400

    try:
        precio_venta = float(data['precio_venta'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El precio de venta debe ser un número válido'}), 400

    try:
        stock = int(data['stock'])
    except (ValueError, TypeError):
        return jsonify({'message': 'El stock debe ser un número entero'}), 400

    try:
        id_categoria = int(data['id_categoria'])
    except (ValueError, TypeError):
        return jsonify({'message': 'La categoría debe ser un número válido'}), 400

    # Validaciones de valores
    if precio_compra <= 0:
        return jsonify({'message': 'El precio de compra debe ser mayor a 0'}), 400

    if precio_venta <= 0:
        return jsonify({'message': 'El precio de venta debe ser mayor a 0'}), 400

    if stock < 0:
        return jsonify({'message': 'El stock no puede ser negativo'}), 400

    if id_categoria <= 0:
        return jsonify({'message': 'La categoría debe ser válida'}), 400

    # Actualizar el producto
    producto.codigo = data['codigo']
    producto.nombre_producto = data['nombre_producto']
    producto.descripcion = data['descripcion']
    producto.precio_compra = precio_compra
    producto.precio_venta = precio_venta
    producto.unidad_medida = data['unidad_medida']
    producto.stock = stock
    producto.estado = data['estado']
    producto.id_categoria = id_categoria

    producto.save()

    return jsonify({
        'message': 'Producto actualizado exitosamente',
        'producto': producto.to_dict()
    }), 200