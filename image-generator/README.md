# AI Image Generator

A beautiful, modern web application for generating AI-powered images with various artistic styles and customization options.

## Features

- **Multiple Art Styles**: Choose from 6 different artistic styles:
  - Realistic (Photorealistic images)
  - Artistic (Artistic and creative)
  - Anime (Anime style artwork)
  - Digital Art (Modern digital art)
  - Oil Painting (Classic oil painting)
  - Watercolor (Soft watercolor style)

- **Flexible Image Sizes**: Generate images in various dimensions:
  - 512×512 (Small)
  - 1024×1024 (Medium)
  - 1024×1792 (Portrait)
  - 1792×1024 (Landscape)

- **User-Friendly Interface**:
  - Clean, modern UI with gradient backgrounds
  - Real-time image generation with loading states
  - Image gallery to view all your creations
  - Download functionality for generated images
  - Delete option to manage your gallery

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

## Technologies Used

- **React**: Frontend framework
- **Tailwind CSS**: Utility-first CSS framework for styling
- **PostCSS**: CSS processing
- **Create React App**: Build tooling

## Getting Started

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn

### Installation

1. Clone the repository or navigate to the project directory:
   ```bash
   cd image-generator
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

4. Open your browser and visit:
   ```
   http://localhost:3000
   ```

### Building for Production

To create a production build:

```bash
npm run build
```

The optimized files will be in the `build` directory.

## Usage

1. **Enter a Prompt**: Describe the image you want to generate in the text area
2. **Select Art Style**: Choose your preferred artistic style from the available options
3. **Choose Image Size**: Select the dimensions for your image
4. **Generate**: Click the "Generate Image" button or press Enter
5. **View & Manage**: Your generated images appear in the gallery below
6. **Download**: Click the Download button to save any image
7. **Delete**: Remove images you no longer need

## Project Structure

```
image-generator/
├── public/
│   ├── index.html
│   └── ...
├── src/
│   ├── App.js          # Main application component
│   ├── App.css         # Application styles
│   ├── index.js        # Entry point
│   └── index.css       # Global styles with Tailwind
├── tailwind.config.js  # Tailwind configuration
├── postcss.config.js   # PostCSS configuration
└── package.json        # Dependencies and scripts
```

## Features in Detail

### Image Generation
- Enter descriptive prompts to create unique images
- Real-time feedback with loading animations
- Keyboard shortcuts (Enter to generate, Shift+Enter for new line)

### Gallery Management
- View all generated images in a responsive grid
- Each image card shows:
  - The generated image
  - Original prompt
  - Selected style and size
  - Timestamp
  - Download and Delete buttons

### Styling Options
The application uses Tailwind CSS for a modern, responsive design with:
- Gradient backgrounds
- Smooth transitions and hover effects
- Card-based layouts
- Responsive grid system

## Customization

### Adding New Styles
Edit the `styles` array in `src/App.js`:

```javascript
const styles = [
  { id: 'your-style', name: 'Your Style', description: 'Description' },
  // ... more styles
];
```

### Changing Colors
Modify the Tailwind configuration in `tailwind.config.js` or use Tailwind's color utilities directly in the components.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions, please open an issue in the repository.

---

**Note**: This is a demo application. In a production environment, you would integrate with actual AI image generation APIs like:
- OpenAI DALL-E
- Stability AI
- Midjourney API
- Other AI image generation services
