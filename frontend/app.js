
const API_URL = "/api/v1";

// (GET)
async function loadProducts() {
    try {
        const response = await fetch(`${API_URL}/`);
        const products = await response.json();

        const tbody = document.getElementById("product-list");
        tbody.innerHTML = "";

        products.forEach(product => {
            const row = document.createElement("tr");
            row.innerHTML = `
                <td>${product.id}</td>
                <td>${product.name}</td>
                <td>${product.description}</td>
                <td>${product.price} ₽</td>
                <td>
                    <button class="btn-edit" onclick="editProduct(${product.id})">Ред.</button>
                    <button class="btn-delete" onclick="deleteProduct(${product.id})">Удал.</button>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error("Ошибка при загрузке:", error);
    }
}

// (POST)
document.getElementById("create-form").addEventListener("submit", async (e) => {
    e.preventDefault();

    const newProduct = {
        name: document.getElementById("name").value,
        description: document.getElementById("description").value,
        price: parseFloat(document.getElementById("price").value)
    };

    try {
        const response = await fetch(`${API_URL}/`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(newProduct)
        });

        if (response.ok) {
            document.getElementById("create-form").reset();
            loadProducts();
        } else {
            alert("Ошибка при создании товара. Проверьте введенные данные.");
        }
    } catch (error) {
        console.error("Ошибка:", error);
    }
});

//  (DELETE)
async function deleteProduct(id) {
    if (!confirm("Вы уверены, что хотите удалить этот товар?")) return;

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        if (response.ok) {
            loadProducts();
        } else {
            alert("Ошибка при удалении.");
        }
    } catch (error) {
        console.error("Ошибка:", error);
    }
}

//  (PATCH) - упрощенный вариант
async function editProduct(id) {
    const newName = prompt("Введите новое название:");
    if (!newName) return;

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "PATCH",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name: newName })
        });

        if (response.ok) {
            loadProducts();
        } else {
            alert("Ошибка при редактировании.");
        }
    } catch (error) {
        console.error("Ошибка:", error);
    }
}

document.addEventListener("DOMContentLoaded", loadProducts);