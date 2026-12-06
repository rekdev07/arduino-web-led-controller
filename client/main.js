const ledColor = document.getElementById("led-color");
const ledLight = document.getElementById("led-light");

const hexToRGB = (hex) => {
  const red = parseInt(hex.slice(1, 3), 16);
  const green = parseInt(hex.slice(3, 5), 16);
  const blue = parseInt(hex.slice(5, 7), 16);

  return { red, green, blue };
};

const setColor = async (rgb) => {
  const request = await fetch(config.apiUrl, {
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
  const hex = e.target.value;

  ledLight.style.fill = hex;

  const rgb = hexToRGB(hex);

  const response = await setColor(rgb);

  console.log(response);
});
