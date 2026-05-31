async function calculate() {

    const num1 = parseFloat(
        document.getElementById("num1").value
    );

    const num2 = parseFloat(
        document.getElementById("num2").value
    );

    const operation =
        document.getElementById("operation").value;

    const response = await fetch("/calculate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            num1,
            num2,
            operation
        })
    });

    const data = await response.json();

    if(data.error){
        alert(data.error);
        return;
    }

    document.getElementById("result").innerText =
        data.result;

    renderHistory(data.history);
}


function renderHistory(history){

    const list =
        document.getElementById("history-list");

    list.innerHTML = "";

    history.forEach(item => {

        const li =
            document.createElement("li");

        li.innerHTML =
            `${item.expression} = ${item.result}`;

        list.appendChild(li);

    });
}


window.onload = async () => {

    const response =
        await fetch("/history");

    const history =
        await response.json();

    renderHistory(history);

};