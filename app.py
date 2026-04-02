const API = "http://localhost:5000/api";

// LOAD PLAYERS
async function loadPlayers() {
  const res = await fetch(API + "/players");
  const data = await res.json();

  let output = "";
  data.forEach(p => {
    output += `
      <div>
        <h3>${p.name}</h3>
        <p>Position: ${p.position}</p>
        <p>Age: ${p.age}</p>
      </div>
    `;
  });

  document.getElementById("players").innerHTML = output;
}

loadPlayers();