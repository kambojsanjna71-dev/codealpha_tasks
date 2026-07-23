// ===============================
// Create Credit Risk Chart
// ===============================

const ctx = document.getElementById("riskChart").getContext("2d");

let riskChart = new Chart(ctx, {
    type: "line",

    data: {
        labels: ["Previous Score", "Current Score"],

        datasets: [{
            label: "Credit Score",

            data: [50, 50],

            fill: true,
            tension: 0.4,
            borderWidth: 3
        }]
    },

    options: {

        responsive: true,

        plugins: {
            legend: {
                display: false
            }
        },

        scales: {

            y: {
                min: 0,
                max: 100
            }
        }
    }
});


// ===============================
// Credit Prediction Form
// ===============================

document
    .getElementById("creditForm")
    .addEventListener("submit", async function (event) {


        event.preventDefault();


        const data = {

            Age: Number(document.getElementById("Age").value),

            Sex: document.getElementById("Sex").value,

            Job: Number(document.getElementById("Job").value),

            Housing: document.getElementById("Housing").value,

            SavingAccounts:
                document.getElementById("SavingAccounts").value,


            CheckingAccount:
                document.getElementById("CheckingAccount").value,


            CreditAmount:
                Number(document.getElementById("CreditAmount").value),


            Duration:
                Number(document.getElementById("Duration").value),


            Purpose:
                document.getElementById("Purpose").value
        };



        try {


            const response = await fetch("/predict", {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)
            });



            const responseData = await response.json();


            console.log(responseData);



            const result = document.getElementById("result");


            let score = 0;

            let confidence = 0;



            // ===============================
            // Good Credit Prediction
            // ===============================

            if (

                responseData.prediction === "Good Credit Risk" ||

                responseData.prediction === "Good" ||

                responseData.prediction === 1 ||

                responseData.prediction === "1"

            ) {



                score = responseData.confidence || 82;


                confidence = responseData.confidence || 91;



                result.className =
                    "result-box result-good";


                result.style.display = "block";


                result.innerHTML =
                    "✅ Good Credit Risk";



                document
                    .getElementById("predictionText")
                    .innerHTML = "Good";



                document
                    .getElementById("loanStatus")
                    .innerHTML = "Approved";

            }



            // ===============================
            // Bad Credit Prediction
            // ===============================

            else {



                score = responseData.confidence || 34;


                confidence = responseData.confidence || 73;



                result.className =
                    "result-box result-bad";



                result.style.display = "block";



                result.innerHTML =
                    "❌ Bad Credit Risk";



                document
                    .getElementById("predictionText")
                    .innerHTML = "Bad";



                document
                    .getElementById("loanStatus")
                    .innerHTML = "Rejected";

            }



            // ===============================
            // Update Dashboard Cards
            // ===============================


            document
                .getElementById("score")
                .innerHTML = Math.round(score);



            document
                .getElementById("confidence")
                .innerHTML =
                Math.round(confidence) + "%";




            // ===============================
            // Update Chart
            // ===============================


            riskChart.data.datasets[0].data =
                [
                    50,
                    score
                ];


            riskChart.update();



        }


        catch (error) {


            console.error(error);


            const result =
                document.getElementById("result");


            result.style.display = "block";


            result.className =
                "result-box result-bad";


            result.innerHTML =
                "⚠️ Server Error. Check FastAPI connection.";

        }


    });