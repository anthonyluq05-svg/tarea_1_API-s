class User:
    def __init__(
        self,
        id,
        dni,
        given_name,
        family_name,
        email,
        phone_number,
        address,
        created_at,
        updated_at,
    ):
        self.id = id
        self.dni = dni
        self.given_name = given_name
        self.family_name = family_name
        self.email = email
        self.phone_number = phone_number
        self.address = address
        self.created_at = created_at
        self.updated_at = updated_at