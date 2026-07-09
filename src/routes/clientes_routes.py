from flask import Blueprint, request, jsonify
from src.models.clientes import Clientes

clientes_bp = Blueprint('clientes', __name__)

#Obtenemos rodo los clientes
@clientes_bp.route('/', methods=['GET'])
def get_clientes():
    clientes = Clientes.get()
    return jsonify([cliente.to_dict() for cliente in clientes])

#Cliente por ID
@clientes_bp.route('/<int:id>', methods=['GET'])
def get_cliente(id):
    cliente = Clientes.get_by_id(id)

    if not cliente:
        return jsonify({"mensaje": "Cliente no encontrado"}), 404

    return jsonify(cliente.to_dict())

@clientes_bp.route('/', methods=['POST'])
def create_cliente():
    data = request.get_json()

    #validaciones campos vacios y campos nuemricos
    if not isinstance(data.get('tipo_identificacion'), str) or data['tipo_identificacion'].strip() == '':
        return jsonify({'message': 'El tipo de identificación debe ser texto válido'}), 400

    if not isinstance(data.get('documento'), str) or data['documento'].strip() == '':
        return jsonify({'message': 'El documento debe ser texto válido'}), 400

    if not isinstance(data.get('nombre'), str) or data['nombre'].strip() == '':
        return jsonify({'message': 'El nombre debe ser texto válido'}), 400

    if not isinstance(data.get('direccion'), str) or data['direccion'].strip() == '':
        return jsonify({'message': 'La dirección debe ser texto válido'}), 400

    if not isinstance(data.get('telefono'), str) or data['telefono'].strip() == '':
        return jsonify({'message': 'El teléfono debe ser texto válido'}), 400

    if not isinstance(data.get('email'), str) or data['email'].strip() == '':
        return jsonify({'message': 'El email debe ser texto válido'}), 400

    # Validacion tipo de Documento
    if data['tipo_identificacion'] not in ["CC", "NIT", "TI", "CE"]:
        return jsonify({'message': 'Tipo de identificación inválido'}), 400

    
 # Creación del objeto después de las validaciones
    cliente = Clientes(
    tipo_identificacion=data['tipo_identificacion'],
    documento=data['documento'],
    nombre=data['nombre'],
    direccion=data['direccion'],
    telefono=data['telefono'],
    fecha_nacimiento=data.get('fecha_nacimiento'),
    email=data['email']
)

    cliente.save()

    return jsonify({
    'message': 'Cliente creado exitosamente',
    'cliente': cliente.to_dict()
    }), 201
    

#Metodo DELETE

@clientes_bp.route('/<int:id>', methods=['DELETE'])
def delete_cliente(id):
    cliente = Clientes.get_by_id(id)
    if cliente:
        cliente.delete()
        return jsonify({'message': 'Cliente eliminado exitosamente'}), 200
    else:
        return jsonify({'message': 'Cliente no encontrado'}), 404