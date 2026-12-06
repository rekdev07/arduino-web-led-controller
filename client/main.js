const ledColor = document.getElementById("led-color");

const hexToRGB = (hex) => {
  const red = parseInt(hex.slice(1, 3), 16);
  const green = parseInt(hex.slice(3, 5), 16);
  const blue = parseInt(hex.slice(5, 7), 16);

  return { red, green, blue };
};

const setColor = async (rgb) => {
  const request = await fetch("http://127.0.0.1:5000/api/set/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(rgb),
  });

  if (!request.ok) {
    console.log("An error has occured");
  }

  const response = await request.json();

  return response;
};

ledColor.addEventListener("change", async (e) => {
  const rgb = hexToRGB(e.target.value);

  const response = await setColor(rgb);

  console.log(response);
});
