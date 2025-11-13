# Django CMS Project with Social Features

A comprehensive Django CMS project with Docker, PostgreSQL database, RESTful API, social features (like/dislike/follow), and a modern React frontend.

## 🚀 Features

### Backend (Django CMS)
- **Django CMS 4.1** - Full-featured content management system
- **PostgreSQL Database** - Robust relational database
- **Django REST Framework** - RESTful API for frontend integration
- **JWT Authentication** - Secure token-based authentication
- **Social Features:**
  - ✅ Like/Dislike system (generic, works with any model)
  - ✅ User follow/unfollow functionality
  - ✅ Comment system with nested replies
  - ✅ Activity feed

### Custom CMS Plugins
- 🌟 **Testimonial Plugin** - Display customer testimonials with ratings
- 🖼️ **Image Gallery Plugin** - Beautiful image galleries
- 📝 **Contact Form Plugin** - Customizable contact forms with email notifications
- ❓ **FAQ Plugin** - Accordion-style FAQ sections
- 🎯 **Call-to-Action Plugin** - Eye-catching CTA sections with backgrounds
- 📱 **Social Feed Plugin** - Display recent social activity

### Frontend (React)
- **React 18** - Modern React with hooks
- **React Router** - Client-side routing
- **React Bootstrap** - Beautiful, responsive UI components
- **Axios** - HTTP client with interceptors
- **JWT Integration** - Automatic token refresh

## 📋 Prerequisites

- Docker & Docker Compose
- Git

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd django-cms
```

### 2. Environment Configuration

**Backend:**
```bash
cd backend
cp .env.example .env
# Edit .env and update the SECRET_KEY and other settings
```

**Frontend:**
```bash
cd frontend
cp .env.example .env
# Edit .env if needed (default should work)
```

### 3. Run Setup Script

**Automated Setup (Recommended):**
```bash
python3 setup.py
```

This will automatically:
- Check Docker installation
- Create environment files
- Build Docker containers
- Start all services (PostgreSQL, Django, React)
- Run database migrations
- Create a superuser account
- Collect static files

**Manual Setup (Alternative):**
```bash
# Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Build and start containers
docker-compose up --build -d

# Wait for database to be ready (about 10 seconds)

# Run migrations
docker-compose exec backend python manage.py migrate

# Create a superuser
docker-compose exec backend python manage.py createsuperuser

# Collect static files
docker-compose exec backend python manage.py collectstatic --noinput
```

## 🌐 Access the Application

- **Frontend:** http://localhost:3000
- **Backend/CMS:** http://localhost:8000
- **Django Admin:** http://localhost:8000/admin
- **API Documentation:** http://localhost:8000/api/

## 📚 API Endpoints

### Authentication
- `POST /api/token/` - Obtain JWT token
- `POST /api/token/refresh/` - Refresh JWT token

### Social Features
- `POST /api/social/likes/toggle/` - Toggle like on an object
- `GET /api/social/likes/` - Get likes for an object
- `POST /api/social/dislikes/toggle/` - Toggle dislike on an object
- `GET /api/social/dislikes/` - Get dislikes for an object
- `POST /api/social/follows/toggle/` - Follow/unfollow a user
- `GET /api/social/follows/followers/?username=<username>` - Get user's followers
- `GET /api/social/follows/following/?username=<username>` - Get who user follows
- `GET /api/social/comments/` - Get comments for an object
- `POST /api/social/comments/` - Create a new comment
- `GET /api/social/users/me/` - Get current user info

### Contact Form
- `POST /api/contact/` - Submit contact form

## 🎨 Using CMS Plugins

1. Login to Django Admin at http://localhost:8000/admin
2. Navigate to Pages and create a new page
3. In the page editor, click "Add Plugin" to add any of the custom plugins:
   - **Testimonial** - Add customer testimonials with star ratings
   - **Gallery** - Create image galleries
   - **Contact Form** - Add contact forms (submissions stored in admin)
   - **FAQ** - Add FAQ sections with collapsible answers
   - **Call to Action** - Add CTA banners
   - **Social Feed** - Display recent social activity

## 🔧 Development

### Backend Development

```bash
# Access Django shell
docker-compose exec backend python manage.py shell

# Create migrations
docker-compose exec backend python manage.py makemigrations

# Run tests
docker-compose exec backend python manage.py test
```

### Frontend Development

```bash
# Install dependencies locally (optional, for IDE support)
cd frontend
npm install

# The app auto-reloads when you edit files in src/
```

## 📦 Project Structure

```
django-cms/
├── backend/
│   ├── djangocms_project/      # Django project settings
│   ├── social_features/         # Social features app (like/dislike/follow)
│   ├── custom_plugins/          # Custom CMS plugins
│   ├── templates/               # Django templates
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── api/                 # API client and services
│   │   ├── components/          # React components
│   │   ├── pages/               # Page components
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── Dockerfile
└── docker-compose.yml
```

## 🎯 Usage Examples

### Like/Dislike Feature

```javascript
// Frontend example
import { toggleLike } from './api/social';

const handleLike = async () => {
  await toggleLike('page', pageId);
};
```

### Follow User

```javascript
import { toggleFollow } from './api/social';

const handleFollow = async (userId) => {
  await toggleFollow(userId);
};
```

### Add Comment

```javascript
import { createComment } from './api/social';

const addComment = async (text) => {
  await createComment({
    content_type: 'page',
    object_id: pageId,
    text: text
  });
};
```

## 🔐 Security Notes

- Change the `SECRET_KEY` in production
- Use strong passwords for database and superuser
- Enable HTTPS in production
- Update `ALLOWED_HOSTS` in settings.py for production
- Set `DEBUG=False` in production
- Configure CORS properly for production domains

## 🚀 Production Deployment

For production deployment:

1. Update environment variables
2. Set `DEBUG=False`
3. Configure proper `ALLOWED_HOSTS`
4. Use a production-grade WSGI server (gunicorn)
5. Set up HTTPS with SSL certificates
6. Use a reverse proxy (nginx)
7. Configure proper database backups
8. Set up monitoring and logging

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Support

For issues and questions:
- Open an issue on GitHub
- Check the Django CMS documentation: https://docs.django-cms.org/
- Django REST Framework docs: https://www.django-rest-framework.org/

## ✨ Future Enhancements

- [ ] Real-time notifications using WebSockets
- [ ] User profiles with avatars
- [ ] Content moderation tools
- [ ] Analytics dashboard
- [ ] Multi-language support
- [ ] Social media integration
- [ ] Email notifications
- [ ] Advanced search functionality
- [ ] Content versioning
- [ ] Mobile app with React Native

---

**Built with ❤️ using Django, React, and Docker**
