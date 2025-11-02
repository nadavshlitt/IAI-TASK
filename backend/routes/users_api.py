from flask_restx import Namespace, Resource, fields
users_ns = Namespace("users", description="Users operations (Blueprint)")

user_model = users_ns.model('User', {
    'id': fields.Integer(readonly=True, description='User ID'),
    'name': fields.String(required=True, description='User name'),
    'email': fields.String(required=True, description='User email'),
})

@users_ns.route("/")
class DummyUsersList(Resource):
    @users_ns.doc('list_users')
    @users_ns.param('id', 'User ID to filter')
    @users_ns.marshal_list_with(user_model)
    def get(self):
        """List all users or a single user by ID"""
        pass

    @users_ns.doc('create_user')
    @users_ns.expect(user_model)
    @users_ns.marshal_with(user_model, code=201)
    def post(self):
        """Create a new user"""
        pass

@users_ns.route("/<int:user_id>")
@users_ns.param('user_id', 'The user identifier')
class DummyUser(Resource):
    @users_ns.doc('update_user')
    @users_ns.expect(user_model)
    @users_ns.marshal_with(user_model)
    def put(self, user_id):
        """Update a user"""
        pass

    @users_ns.doc('delete_user')
    def delete(self, user_id):
        """Delete a user"""
        pass