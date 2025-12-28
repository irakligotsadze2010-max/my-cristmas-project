const express = require('express');
const bcrypt = require('bcryptjs');
const app = express();


app.use(express.json());


const users = [];

app.post('/register', async (req, res) => {
    try {
        const { username, email, password } = req.body;

       
        if (!username || !email || !password) {
            return res.status(400).json({ message: "გთხოვთ შეავსოთ ყველა ველი" });
        }

        
        const userExists = users.find(user => user.email === email);
        if (userExists) {
            return res.status(400).json({ message: "მომხმარებელი ამ მეილით უკვე არსებობს" });
        }

       
        const hashedPassword = await bcrypt.hash(password, 10);

       
        const newUser = {
            id: Date.now(),
            username,
            email,
            password: hashedPassword 
        };

       
        users.push(newUser);

        res.status(201).json({ message: "რეგისტრაცია წარმატებით დასრულდა!" });
        console.log("მომხმარებლების სია:", users);

    } catch (error) {
        res.status(500).json({ message: "სერვერული შეცდომა" });
    }
});

app.listen(3000, () => console.log('Server runs on port 3000'));

document.getElementById('registrationForm').addEventListener('submit', async (e) => {
    e.preventDefault(); 

    const userData = {
        username: e.target.username.value,
        email: e.target.email.value,
        password: e.target.password.value
    };

    const response = await fetch('/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(userData)
    });

    const result = await response.json();

    if (response.ok) {
        alert("რეგისტრაცია წარმატებულია!");
        window.location.href = 'index.html'; 
    } else {
        alert(result.message);
    }
});